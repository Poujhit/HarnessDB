#!/usr/bin/env python3
"""
OpenClaw 

================================================================================

================================================================================

 OpenViking :

  afterTurn  commit  assemble  sessionId   

:
  1. afterTurn:  OV sessionsessionId 
  2. commit:  + cards/events/profile 
  3. assemble:  latest_archive_overview + active
     messages 
  4. budget trimming:  token budget  archive overview 
  5. sessionId :  OV sessionId sessionKey 
  6. : auto-recall 

:
  12 
  

:
  -  (hard): afterTurn commit_countsessionIdoverview 
  - LLM  (soft): Assemble/Recall  >= 50%

================================================================================

================================================================================

  Phase 1:  (12 )  
  Phase 2: afterTurn    OV session 
  Phase 3: Commit    commit, 
  Phase 4: Assemble   ,  + budget trimming
  Phase 5: SessionId    sessionKey 
  Phase 6:  (3 )   auto-recall

================================================================================

================================================================================

  1. OpenViking 
  2. OpenClaw Gateway  OpenViking 
  3. LLM Gateway  LLM 
  4.  Gateway auth token

   openclaw.json :
    - plugins.slots.contextEngine = "openviking"
    - plugins.slots.memory = "none"
    - plugins.entries.openviking.enabled = true
    - plugins.entries.openviking.config.autoCapture = true
    - plugins.entries.openviking.config.autoRecall = true
    - plugins.entries.openviking.config.commitTokenThreshold = 50
        auto-commit  50token
         10000 auto-commit 
        Phase 3  commit 

================================================================================

================================================================================

  :
    pip install requests rich

  :
    python test-memory-chain.py --phase all \\
        --gateway http://127.0.0.1:19789 \\
        --openviking http://127.0.0.1:2934 \\
        --token <your_gateway_token>

  :
    python test-memory-chain.py --phase chat
    python test-memory-chain.py --phase afterTurn
    python test-memory-chain.py --phase commit
    python test-memory-chain.py --phase assemble
    python test-memory-chain.py --phase session-id
    python test-memory-chain.py --phase recall

  :

  :
    -  8-12 
    -  OV  session 

================================================================================

================================================================================

  1. LLM :
     Assemble  Recall  LLM 
     temperature  50% 
     

  2. auto-commit :
     Gateway  afterTurn  auto-commit commit 
     auto_committed=True 

  3. :
      LLM  Recall 
     

  4. sessionId :
     Gateway  UUID  OV sessionId user_id
      OV sessions  sessionId

================================================================================

================================================================================

  29/29 :
    - Phase 1: 12 
    - Phase 2~3: afterTurn , commit 
    - Phase 4: Assemble Q1/Q2  >= 50%
    - Phase 5: sessionId 
    - Phase 6: Recall Q1/Q2/Q3  >= 50%
"""

import argparse
import io
import json
import os
import sys
import time
import uuid
from datetime import datetime
from typing import Any

import requests
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table
from rich.tree import Tree

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


USER_ID = f"test-chain-{uuid.uuid4().hex[:8]}"
DISPLAY_NAME = ""
DEFAULT_GATEWAY = "http://127.0.0.1:19789"
DEFAULT_OPENVIKING = "http://127.0.0.1:2934"
AGENT_ID = "main"

console = Console(force_terminal=True)


assertions: list[dict] = []


def check(label: str, condition: bool, detail: str = ""):
    """"""
    assertions.append({"label": label, "ok": condition, "detail": detail})
    icon = "[green]PASS[/green]" if condition else "[red]FAIL[/red]"
    msg = f"  {icon} {label}"
    if detail:
        msg += f"  [dim]({detail})[/dim]"
    console.print(msg)



CHAT_MESSAGES = [
    " Python  Go",
    " PostgreSQL1005000",
    " Redis",
    " snake_case PR  review",
    "9 code review ",
    "",
    "60%",
    " Kafka  RabbitMQ Kafka RabbitMQ 1000",
    "832111bug",
    "",
    " Prometheus + Grafana ELK StackOpenTelemetry ",
    " bug",
]

ASSEMBLE_FOLLOWUP_MESSAGES = [
    {
        "question": "",
        "anchor_keywords": ["", "", "60%"],
        "hook": "assemble  latest_archive_overview ",
    },
    {
        "question": "Kafka  RabbitMQ ",
        "anchor_keywords": ["Kafka", "RabbitMQ"],
        "hook": "assemble  latest_archive_overview ",
    },
]

RECALL_QUESTIONS = [
    {
        "question": " {marker} ",
        "expected_keywords": ["", "", "Python", "Go"],
    },
    {
        "question": " {marker} ",
        "expected_keywords": ["", "", ""],
    },
    {
        "question": " {marker} ",
        "expected_keywords": ["8", ""],
    },
]


def test_marker(user_id: str) -> str:
    return f"OV-E2E-MARKER:{user_id}"


def chat_message_for_turn(user_id: str, index: int, message: str) -> str:
    if index == 1:
        return f"{message}\n\n OpenViking e2e {test_marker(user_id)}"
    return message


def flatten_message_text(value: Any) -> str:
    chunks: list[str] = []
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        for item in value:
            chunks.append(flatten_message_text(item))
        return "\n".join(part for part in chunks if part)
    if isinstance(value, dict):
        for key in ("text", "content", "summary", "latest_archive_overview"):
            raw = value.get(key)
            if isinstance(raw, str):
                chunks.append(raw)
        for key in ("parts", "messages", "content"):
            raw = value.get(key)
            if isinstance(raw, list):
                chunks.append(flatten_message_text(raw))
        return "\n".join(part for part in chunks if part)
    return ""


def flatten_context_text(ctx: dict | None) -> str:
    if not isinstance(ctx, dict):
        return ""
    chunks = [
        str(ctx.get("latest_archive_overview") or ""),
        flatten_message_text(ctx.get("pre_archive_abstracts")),
        flatten_message_text(ctx.get("messages")),
    ]
    return "\n".join(part for part in chunks if part)



_gateway_token: str = ""


def discover_gateway_token() -> str:
    """ gateway auth token"""
    import pathlib

    candidates = [
        pathlib.Path.cwd() / "config" / ".openclaw" / "openclaw.json",
        pathlib.Path.home() / ".openclaw" / "openclaw.json",
    ]
    state_dir = os.environ.get("OPENCLAW_STATE_DIR")
    if state_dir:
        candidates.insert(0, pathlib.Path(state_dir) / "openclaw.json")

    for p in candidates:
        try:
            cfg = json.loads(p.read_text(encoding="utf-8"))
            token = cfg.get("gateway", {}).get("auth", {}).get("token", "")
            if token:
                return token
        except Exception:
            continue
    return ""


def set_gateway_token(token: str):
    global _gateway_token
    _gateway_token = token


#  Gateway / OpenViking API 


def send_message(gateway_url: str, message: str, user_id: str) -> dict:
    """ OpenClaw Responses API """
    headers = {"Content-Type": "application/json"}
    if _gateway_token:
        headers["Authorization"] = f"Bearer {_gateway_token}"
    resp = requests.post(
        f"{gateway_url}/v1/responses",
        headers=headers,
        json={"model": "openclaw", "input": message, "user": user_id},
        timeout=300,
    )
    resp.raise_for_status()
    return resp.json()


def extract_reply_text(data: dict) -> str:
    """ Responses API """
    for item in data.get("output", []):
        if item.get("type") == "message" and item.get("role") == "assistant":
            for part in item.get("content", []):
                if part.get("type") in ("text", "output_text"):
                    return part.get("text", "")
    return "()"


class OpenVikingInspector:
    """OpenViking """

    def __init__(self, base_url: str, api_key: str = "", agent_id: str = AGENT_ID):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.agent_id = agent_id

    def _headers(self) -> dict:
        h: dict[str, str] = {"Content-Type": "application/json"}
        if self.api_key:
            h["X-API-Key"] = self.api_key
        if self.agent_id:
            h["X-OpenViking-Agent"] = self.agent_id
        return h

    def _get(self, path: str, timeout: int = 10) -> dict | None:
        try:
            resp = requests.get(f"{self.base_url}{path}", headers=self._headers(), timeout=timeout)
            if resp.status_code == 200:
                data = resp.json()
                return data.get("result", data)
            return None
        except Exception as e:
            console.print(f"[dim]GET {path} : {e}[/dim]")
            return None

    def _post(self, path: str, body: dict | None = None, timeout: int = 30) -> dict | None:
        try:
            resp = requests.post(
                f"{self.base_url}{path}",
                headers=self._headers(),
                json=body or {},
                timeout=timeout,
            )
            if resp.status_code == 200:
                data = resp.json()
                return data.get("result", data)
            return None
        except Exception as e:
            console.print(f"[dim]POST {path} : {e}[/dim]")
            return None

    def health_check(self) -> bool:
        try:
            resp = requests.get(f"{self.base_url}/health", timeout=5)
            return resp.status_code == 200
        except Exception:
            return False

    def get_session(self, session_id: str) -> dict | None:
        return self._get(f"/api/v1/sessions/{session_id}")

    def get_session_messages(self, session_id: str) -> list | None:
        result = self._get(f"/api/v1/sessions/{session_id}/messages")
        if isinstance(result, list):
            return result
        if isinstance(result, dict):
            return result.get("messages", [])
        return None

    def get_session_context(self, session_id: str, token_budget: int = 128000) -> dict | None:
        return self._get(f"/api/v1/sessions/{session_id}/context?token_budget={token_budget}")

    def commit_session(self, session_id: str, wait: bool = True) -> dict | None:
        result = self._post(f"/api/v1/sessions/{session_id}/commit", timeout=120)
        if not result:
            return None

        if wait and result.get("task_id"):
            task_id = result["task_id"]
            deadline = time.time() + 120
            while time.time() < deadline:
                time.sleep(0.5)
                task = self._get(f"/api/v1/tasks/{task_id}")
                if not task:
                    continue
                if task.get("status") == "completed":
                    result["status"] = "completed"
                    result["memories_extracted"] = task.get("result", {}).get(
                        "memories_extracted", {}
                    )
                    return result
                if task.get("status") == "failed":
                    result["status"] = "failed"
                    result["error"] = task.get("error")
                    return result

        return result

    def search_memories(
        self, query: str, target_uri: str = "viking://user/memories", limit: int = 10
    ) -> list:
        result = self._post(
            "/api/v1/search/find",
            {"query": query, "target_uri": target_uri, "limit": limit},
        )
        if isinstance(result, dict):
            return result.get("memories", [])
        return []

    def list_sessions(self) -> list:
        result = self._get("/api/v1/sessions")
        if isinstance(result, list):
            return result
        return []

    def find_session_for_user(self, user_hint: str) -> str | None:
        """ OV session  session
        Gateway  UUID  user_id  OV session_id
         marker session"""
        sessions = self.list_sessions()
        real_sessions = [
            s
            for s in sessions
            if isinstance(s, dict) and not s.get("session_id", "").startswith("memory-store-")
        ]
        if not real_sessions:
            return None

        marker = test_marker(user_hint)
        best_id: str | None = None
        best_score = 0
        for s in real_sessions:
            sid = s.get("session_id", "")
            if not sid:
                continue
            if sid == user_hint:
                return sid
            ctx = self.get_session_context(sid)
            text = flatten_context_text(ctx)
            messages = self.get_session_messages(sid)
            text += "\n" + flatten_message_text(messages)
            score = 0
            if marker in text:
                score += 100
            if user_hint in text:
                score += 20
            if "" in text:
                score += 5
            if "PostgreSQL" in text:
                score += 5
            if score > best_score:
                best_score = score
                best_id = sid

        return best_id if best_score >= 100 else None

    def list_fs(self, uri: str) -> list:
        result = self._get(f"/api/v1/fs/ls?uri={uri}&output=original")
        return result if isinstance(result, list) else []

    def read_fs(self, uri: str) -> str | None:
        """ fs """
        result = self._get(f"/api/v1/content/read?uri={uri}")
        if isinstance(result, str):
            return result
        if isinstance(result, dict):
            return result.get("content")
        return None




def render_reply(text: str, title: str = ""):
    lines = text.split("\n")
    if len(lines) > 25:
        text = "\n".join(lines[:25]) + f"\n\n... ( {len(lines)} )"
    console.print(Panel(Markdown(text), title=f"[green]{title}[/green]", border_style="green"))


def render_json(data: Any, title: str = "JSON"):
    console.print(
        Panel(json.dumps(data, indent=2, ensure_ascii=False, default=str)[:2000], title=title)
    )


def render_session_info(info: dict, title: str = "Session "):
    table = Table(title=title, show_header=True)
    table.add_column("", style="cyan")
    table.add_column("", style="green")
    for key, value in info.items():
        if isinstance(value, (dict, list)):
            value = json.dumps(value, ensure_ascii=False)
        table.add_row(str(key), str(value)[:120])
    console.print(table)




def run_phase_chat(gateway_url: str, user_id: str, delay: float, verbose: bool) -> tuple[int, int]:
    """Phase 1:    afterTurn """
    console.print()
    console.rule(f"[bold]Phase 1:  ({len(CHAT_MESSAGES)} )  afterTurn [/bold]")
    console.print(f"[yellow]ID:[/yellow] {user_id}")
    console.print(f"[yellow]Gateway:[/yellow] {gateway_url}")
    console.print()

    total = len(CHAT_MESSAGES)
    ok = fail = 0

    for i, base_msg in enumerate(CHAT_MESSAGES, 1):
        msg = chat_message_for_turn(user_id, i, base_msg)
        console.rule(f"[dim]Turn {i}/{total}[/dim]", style="dim")
        console.print(
            Panel(
                msg[:200] + ("..." if len(msg) > 200 else ""),
                title=f"[bold cyan] [{i}/{total}][/bold cyan]",
                border_style="cyan",
            )
        )
        try:
            data = send_message(gateway_url, msg, user_id)
            reply = extract_reply_text(data)
            render_reply(reply[:500] + ("..." if len(reply) > 500 else ""))
            ok += 1
        except Exception as e:
            console.print(f"[red][ERROR][/red] {e}")
            fail += 1

        if i < total:
            time.sleep(delay)

    console.print()
    console.print(f"[yellow]:[/yellow] {ok} , {fail} ")

    wait = max(delay * 2, 5)
    console.print(f"[yellow] {wait:.0f}s  afterTurn ...[/yellow]")
    time.sleep(wait)

    return ok, fail




def run_phase_after_turn(openviking_url: str, user_id: str, verbose: bool) -> tuple[bool, str]:
    """Phase 2: afterTurn    OV session 
     (success, resolved_session_id)"""
    console.print()
    console.rule("[bold]Phase 2: afterTurn    OV session [/bold]")
    console.print()
    console.print("[dim]:[/dim]")
    console.print("[dim]- afterTurn  OV session[/dim]")
    console.print("[dim]- session.message_count > 0[/dim]")
    console.print("[dim]- pending_tokens > 0 ( commit)[/dim]")
    console.print()

    inspector = OpenVikingInspector(openviking_url)

    console.print("[bold]2.1 OpenViking [/bold]")
    healthy = inspector.health_check()
    check("OpenViking ", healthy)
    if not healthy:
        return False, user_id

    console.print("\n[bold]2.2 Session  & [/bold]")
    resolved_id = inspector.find_session_for_user(user_id)

    if resolved_id and resolved_id != user_id:
        console.print(f"  [yellow]Gateway  session_id: {resolved_id} ( user_id)[/yellow]")

    check("Session ", resolved_id is not None, f"resolved_id={resolved_id}")

    if not resolved_id:
        console.print("[red]OV  session[/red]")
        return False, user_id

    session_info = inspector.get_session(resolved_id)
    if not session_info:
        console.print("[red]Session [/red]")
        return False, resolved_id

    if verbose:
        render_session_info(session_info, f"Session: {resolved_id}")

    msg_count = session_info.get("message_count", 0)
    commit_count = session_info.get("commit_count", 0)
    has_activity = msg_count > 0 or commit_count > 0
    check(
        "afterTurn  (message_count > 0  commit_count > 0)",
        has_activity,
        f"message_count={msg_count}, commit_count={commit_count}",
    )

    pending = session_info.get("pending_tokens", 0)
    if commit_count == 0:
        check(
            "pending_tokens > 0 ( commit )",
            pending > 0,
            f"pending_tokens={pending}",
        )
    else:
        console.print(
            f"  [dim]auto-commit  (commit_count={commit_count})"
            f"pending_tokens={pending} [/dim]"
        )

    auto_committed = commit_count > 0

    console.print("\n[bold]2.3 [/bold]")
    ctx = inspector.get_session_context(resolved_id)
    if ctx:
        ctx_messages = ctx.get("messages", [])
        overview = ctx.get("latest_archive_overview", "")
        all_text = flatten_context_text(ctx)

        check(
            "context  (messages  overview)",
            len(ctx_messages) > 0 or bool(overview),
            f"messages={len(ctx_messages)}, overview_len={len(overview)}",
        )

        sample_text = ""
        check(
            f"{sample_text}",
            sample_text in all_text,
            " afterTurn ",
        )

        sample_text_2 = "PostgreSQL"
        check(
            f"{sample_text_2}",
            sample_text_2 in all_text,
            "",
        )

        marker = test_marker(user_id)
        check(
            f"{marker}",
            marker in all_text,
            " session",
        )

        if verbose and ctx.get("stats"):
            console.print(f"  [dim]stats: {ctx['stats']}[/dim]")
    else:
        messages = inspector.get_session_messages(resolved_id)
        if messages is not None:
            check(" session ", True, f" {len(messages)} ")
        else:
            check(" session ", False, "GET messages  None")

    return True, resolved_id, auto_committed




def run_phase_commit(
    openviking_url: str,
    session_id: str,
    verbose: bool,
    auto_committed: bool = False,
) -> bool:
    """Phase 3: Commit    commit, """
    console.print()
    console.rule("[bold]Phase 3: Commit    session.commit()[/bold]")
    console.print()
    console.print("[dim]:[/dim]")
    console.print("[dim]- commit  status=completed/accepted[/dim]")
    console.print("[dim]-  (auto-commit)[/dim]")
    console.print("[dim]-  (memories_extracted > 0)[/dim]")
    console.print(f"[dim]-  session_id: {session_id}[/dim]")
    if auto_committed:
        console.print("[yellow]: Gateway  auto-commit,  commit [/yellow]")
    console.print()

    inspector = OpenVikingInspector(openviking_url)

    console.print("[bold]3.1  session.commit()[/bold]")
    console.print("[dim] commit  ( 1-2 )...[/dim]")

    commit_result = inspector.commit_session(session_id, wait=True)
    if auto_committed and not commit_result:
        check(
            "commit ",
            True,
            "auto-commit ,  commit ",
        )
    else:
        check("commit ", commit_result is not None)

    if not commit_result:
        if auto_committed:
            console.print("[yellow]auto-commit ,  commit [/yellow]")
        else:
            console.print("[red]Commit [/red]")
            return False

    if commit_result:
        if verbose:
            render_json(commit_result, "Commit ")

        status = commit_result.get("status", "unknown")
        check(
            "commit status  completed  accepted",
            status in ("completed", "accepted"),
            f"status={status}",
        )

        archived = commit_result.get("archived", False)
        if auto_committed and not archived:
            check(
                " (auto-commit )",
                True,
                "auto-commit ,  commit ",
            )
        else:
            check("archived=true ()", archived is True, f"archived={archived}")

        memories = commit_result.get("memories_extracted", {})
        total_mem = sum(memories.values()) if memories else 0
        if auto_committed and total_mem == 0:
            check(
                " (auto-commit )",
                True,
                "auto-commit ",
            )
        else:
            check(
                "memories_extracted > 0 ()",
                total_mem > 0,
                f"total={total_mem}, categories={memories}",
            )

    console.print("\n[bold]3.2 Session [/bold]")
    post_session = inspector.get_session(session_id)
    if post_session:
        commit_count = post_session.get("commit_count", 0)
        check(
            "commit_count >= 1",
            commit_count >= 1,
            f"commit_count={commit_count}",
        )

        total_memories = post_session.get("memories_extracted", {})
        total_mem_count = sum(total_memories.values()) if isinstance(total_memories, dict) else 0
        check(
            " > 0",
            total_mem_count > 0,
            f"total={total_mem_count}, categories={total_memories}",
        )

        post_pending = post_session.get("pending_tokens", 0)
        console.print(f"  [dim]commit  pending_tokens={post_pending}[/dim]")

    console.print("\n[bold]3.3 [/bold]")
    ctx_after = inspector.get_session_context(session_id)
    if ctx_after:
        has_summary_archive = bool(ctx_after.get("latest_archive_overview"))
        check(
            "context  latest_archive_overview",
            has_summary_archive,
            f"overview={'' if has_summary_archive else ''}",
        )

        if has_summary_archive:
            overview = ctx_after.get("latest_archive_overview", "")
            check(
                "latest_archive_overview  ()",
                len(overview) > 10,
                f"overview ={len(overview)} chars",
            )
            if verbose:
                console.print(f"  [dim]overview  200 : {overview[:200]}...[/dim]")
    else:
        check("context ", False)

    if ctx_after:
        stats = ctx_after.get("stats", {})
        archive_tokens = stats.get("archiveTokens", 0)
        check(
            "archiveTokens > 0 ( token )",
            archive_tokens > 0,
            f"archiveTokens={archive_tokens}",
        )

    return True




def run_phase_assemble(
    gateway_url: str,
    openviking_url: str,
    user_id: str,
    session_id: str,
    delay: float,
    verbose: bool,
) -> bool:
    """Phase 4: Assemble    latest archive overview """
    console.print()
    console.rule("[bold]Phase 4: Assemble   [/bold]")
    console.print()
    console.print("[dim]:[/dim]")
    console.print(
        "[dim]-  assemble():  OV latest_archive_overview + active messages [/dim]"
    )
    console.print("[dim]-  Phase 1 [/dim]")
    console.print("[dim]- context  latest_archive_overview ( assemble )[/dim]")
    console.print(f"[dim]- OV session_id: {session_id}[/dim]")
    console.print()

    inspector = OpenVikingInspector(openviking_url)

    console.print("[bold]4.1  assemble [/bold]")
    ctx = inspector.get_session_context(session_id)
    if ctx:
        has_summary_archive = bool(ctx.get("latest_archive_overview"))
        check(
            "context  latest_archive_overview",
            has_summary_archive,
            f"latest_archive_overview={'' if has_summary_archive else ''}",
        )
    else:
        check("context ", False)

    console.print("\n[bold]4.2 Assemble budget trimming[/bold]")
    tiny_ctx = inspector.get_session_context(session_id, token_budget=1)
    if tiny_ctx:
        stats = tiny_ctx.get("stats", {})
        total_archives = stats.get("totalArchives", 0)
        included = stats.get("includedArchives", 0)
        dropped = stats.get("droppedArchives", 0)
        check(
            "budget=1  latest_archive_overview ",
            included == 0 or dropped > 0,
            f"total={total_archives}, included={included}, dropped={dropped}",
        )
        active_tokens = stats.get("activeTokens", 0)
        console.print(
            f"  [dim]activeTokens={active_tokens}, archiveTokens={stats.get('archiveTokens', 0)}[/dim]"
        )
    else:
        check("tiny budget context ", False)

    console.print("\n[bold]4.3    assemble [/bold]")
    console.print(f"[yellow]ID:[/yellow] {user_id} ()")
    console.print()

    total = len(ASSEMBLE_FOLLOWUP_MESSAGES)
    for i, item in enumerate(ASSEMBLE_FOLLOWUP_MESSAGES, 1):
        q = item["question"].format(marker=test_marker(user_id))
        keywords = item["anchor_keywords"]

        console.rule(f"[dim]Assemble  {i}/{total}[/dim]", style="dim")
        console.print(
            Panel(
                f"{q}\n\n[dim]: {', '.join(keywords)}[/dim]\n[dim]Hook: {item['hook']}[/dim]",
                title=f"[bold cyan]Assemble Q{i}[/bold cyan]",
                border_style="cyan",
            )
        )

        try:
            data = send_message(gateway_url, q, user_id)
            reply = extract_reply_text(data)
            render_reply(reply)

            reply_lower = reply.lower()
            hits = [kw for kw in keywords if kw.lower() in reply_lower]
            hit_rate = len(hits) / len(keywords) if keywords else 0
            check(
                f"Assemble Q{i}:  ( >= 50%)",
                hit_rate >= 0.5,
                f"={hits}, ={[k for k in keywords if k not in hits]}, rate={hit_rate:.0%}",
            )
        except Exception as e:
            check(f"Assemble Q{i}: ", False, str(e))

        if i < total:
            time.sleep(delay)

    console.print("\n[bold]4.4 Assemble  afterTurn [/bold]")
    time.sleep(3)
    post_ctx = inspector.get_session_context(session_id)
    if post_ctx:
        post_msg_count = len(post_ctx.get("messages", []))
        check(
            " active messages ",
            post_msg_count > 0,
            f"active messages={post_msg_count}",
        )

    return True




def run_phase_session_id(
    openviking_url: str,
    user_id: str,
    session_id: str,
    verbose: bool,
) -> bool:
    """Phase 5: SessionId    sessionId"""
    console.print()
    console.rule("[bold]Phase 5: SessionId [/bold]")
    console.print()
    console.print("[dim]:[/dim]")
    console.print("[dim]-  OV session_id[/dim]")
    console.print("[dim]-  sessionKey  ID  session[/dim]")
    console.print("[dim]- context  session_id [/dim]")
    console.print(f"[dim]- resolved session_id: {session_id}[/dim]")
    console.print()

    inspector = OpenVikingInspector(openviking_url)

    console.print("[bold]5.1 OV session [/bold]")
    session = inspector.get_session(session_id)
    check(
        f"OV session (id={session_id[:24]}...) ",
        session is not None,
        f"user_id={user_id}",
    )

    console.print("\n[bold]5.2  sessionKey [/bold]")
    stale_variants = [
        f"sk:{user_id}",
        f"sessionKey:{user_id}",
        f"key:{user_id}",
    ]
    for variant in stale_variants:
        stale = inspector.get_session(variant)
        is_absent = stale is None or stale.get("message_count", 0) == 0
        check(
            f" session{variant}",
            is_absent,
            " sessionKey " if is_absent else f": {stale}",
        )

    console.print("\n[bold]5.3  sessionId [/bold]")
    ctx = inspector.get_session_context(session_id)
    if ctx:
        has_data = bool(ctx.get("latest_archive_overview")) or len(ctx.get("messages", [])) > 0
        check(
            "context(session_id) ",
            has_data,
            f"overview={'' if ctx.get('latest_archive_overview') else ''}, messages={len(ctx.get('messages', []))}",
        )
    else:
        check("context(session_id) ", False)

    console.print("\n[bold]5.4 Commit  sessionId[/bold]")
    if session:
        cc = session.get("commit_count", 0)
        check(
            "session  commit ",
            cc > 0,
            f"commit_count={cc}",
        )

    return True




def run_phase_recall(gateway_url: str, user_id: str, delay: float, verbose: bool) -> list:
    """Phase 6:    before_prompt_build auto-recall"""
    console.print()
    console.rule(f"[bold]Phase 6:  ({len(RECALL_QUESTIONS)} )  auto-recall[/bold]")
    console.print()
    console.print("[dim]:[/dim]")
    console.print("[dim]-  ( session) [/dim]")
    console.print("[dim]- before_prompt_build  memory search [/dim]")
    console.print("[dim]-  Phase 1 [/dim]")
    console.print()

    verify_user = f"{user_id}-recall-{uuid.uuid4().hex[:4]}"
    console.print(f"[yellow]:[/yellow] {verify_user} ( session)")
    console.print()

    results = []
    total = len(RECALL_QUESTIONS)

    for i, item in enumerate(RECALL_QUESTIONS, 1):
        q = item["question"].format(marker=test_marker(user_id))
        expected = item["expected_keywords"]

        console.rule(f"[dim]Recall {i}/{total}[/dim]", style="dim")
        console.print(
            Panel(
                f"{q}\n\n[dim]: {', '.join(expected)}[/dim]",
                title=f"[bold cyan]Recall Q{i}[/bold cyan]",
                border_style="cyan",
            )
        )

        try:
            data = send_message(gateway_url, q, verify_user)
            reply = extract_reply_text(data)
            render_reply(reply)

            reply_lower = reply.lower()
            hits = [kw for kw in expected if kw.lower() in reply_lower]
            hit_rate = len(hits) / len(expected) if expected else 0
            success = hit_rate >= 0.5

            check(
                f"Recall Q{i}:  >= 50%",
                success,
                f"={hits}, rate={hit_rate:.0%}",
            )
            results.append({"question": q, "hits": hits, "hit_rate": hit_rate, "success": success})
        except Exception as e:
            check(f"Recall Q{i}: ", False, str(e))
            results.append({"question": q, "hits": [], "hit_rate": 0, "success": False})

        if i < total:
            time.sleep(delay)

    return results




def run_full_test(gateway_url: str, openviking_url: str, user_id: str, delay: float, verbose: bool):
    console.print()
    console.print(
        Panel.fit(
            f"[bold]OpenClaw [/bold]\n\n"
            f"Gateway: {gateway_url}\n"
            f"OpenViking: {openviking_url}\n"
            f"User ID: {user_id}\n"
            f": {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            title="",
        )
    )

    # Phase 1: Chat
    chat_ok, chat_fail = run_phase_chat(gateway_url, user_id, delay, verbose)

    _, resolved_session_id, auto_committed = run_phase_after_turn(openviking_url, user_id, verbose)

    # Phase 3: Commit
    run_phase_commit(openviking_url, resolved_session_id, verbose, auto_committed)

    console.print("\n[yellow] 10s ...[/yellow]")
    time.sleep(10)

    run_phase_assemble(gateway_url, openviking_url, user_id, resolved_session_id, delay, verbose)

    run_phase_session_id(openviking_url, user_id, resolved_session_id, verbose)

    run_phase_recall(gateway_url, user_id, delay, verbose)

    console.print()
    console.rule("[bold][/bold]")

    passed = sum(1 for a in assertions if a["ok"])
    failed = sum(1 for a in assertions if not a["ok"])
    total = len(assertions)

    table = Table(title=f": {passed}/{total} ")
    table.add_column("#", style="bold", width=4)
    table.add_column("", width=6)
    table.add_column("", max_width=60)
    table.add_column("", style="dim", max_width=50)

    for i, a in enumerate(assertions, 1):
        status = "[green]PASS[/green]" if a["ok"] else "[red]FAIL[/red]"
        table.add_row(str(i), status, a["label"][:60], (a.get("detail") or "")[:50])

    console.print(table)

    tree = Tree(f"[bold]: {passed}/{total}, : {failed}[/bold]")
    tree.add(f"Phase 1:   {chat_ok}  / {chat_fail} ")

    fail_list = [a for a in assertions if not a["ok"]]
    if fail_list:
        fail_branch = tree.add(f"[red] ({len(fail_list)})[/red]")
        for a in fail_list:
            fail_branch.add(f"[red]FAIL[/red] {a['label']}")

    console.print(tree)

    if failed == 0:
        console.print("\n[green bold][/green bold]")
    else:
        console.print(f"\n[red bold] {failed} [/red bold]")




def main():
    global AGENT_ID
    parser = argparse.ArgumentParser(
        description="OpenClaw ",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
:
    python test-memory-chain.py
    python test-memory-chain.py --gateway http://127.0.0.1:18790
    python test-memory-chain.py --phase chat
    python test-memory-chain.py --phase afterTurn --user-id test-chain-abc123
    python test-memory-chain.py --phase assemble --user-id test-chain-abc123
    python test-memory-chain.py --verbose
        """,
    )
    parser.add_argument(
        "--gateway",
        default=DEFAULT_GATEWAY,
        help=f"OpenClaw Gateway  (: {DEFAULT_GATEWAY})",
    )
    parser.add_argument(
        "--openviking",
        default=DEFAULT_OPENVIKING,
        help=f"OpenViking  (: {DEFAULT_OPENVIKING})",
    )
    parser.add_argument(
        "--user-id",
        default=USER_ID,
        help="ID (: )",
    )
    parser.add_argument(
        "--phase",
        choices=["all", "chat", "afterTurn", "commit", "assemble", "session-id", "recall"],
        default="all",
        help=" (: all)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=2.0,
        help=" (: 2)",
    )
    parser.add_argument(
        "--token",
        default="",
        help="Gateway auth token (:  openclaw.json )",
    )
    parser.add_argument(
        "--agent-id",
        default=AGENT_ID,
        help=f"OpenViking agent ID (: {AGENT_ID})",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="",
    )
    args = parser.parse_args()

    gateway_url = args.gateway.rstrip("/")
    openviking_url = args.openviking.rstrip("/")
    user_id = args.user_id

    token = args.token or discover_gateway_token()
    set_gateway_token(token)

    AGENT_ID = args.agent_id

    console.print("[bold]OpenClaw [/bold]")
    console.print(f"[yellow]Gateway:[/yellow] {gateway_url}")
    console.print(f"[yellow]OpenViking:[/yellow] {openviking_url}")
    console.print(f"[yellow]User ID:[/yellow] {user_id}")

    if args.phase == "all":
        run_full_test(gateway_url, openviking_url, user_id, args.delay, args.verbose)
    elif args.phase == "chat":
        run_phase_chat(gateway_url, user_id, args.delay, args.verbose)
    elif args.phase == "afterTurn":
        _, _, _ = run_phase_after_turn(openviking_url, user_id, args.verbose)
    elif args.phase == "commit":
        inspector = OpenVikingInspector(openviking_url, agent_id=AGENT_ID)
        sid = inspector.find_session_for_user(user_id) or user_id
        session_info = inspector.get_session(sid)
        ac = (session_info.get("commit_count", 0) > 0) if session_info else False
        run_phase_commit(openviking_url, sid, args.verbose, ac)
    elif args.phase == "assemble":
        inspector = OpenVikingInspector(openviking_url, agent_id=AGENT_ID)
        sid = inspector.find_session_for_user(user_id) or user_id
        run_phase_assemble(gateway_url, openviking_url, user_id, sid, args.delay, args.verbose)
    elif args.phase == "session-id":
        inspector = OpenVikingInspector(openviking_url, agent_id=AGENT_ID)
        sid = inspector.find_session_for_user(user_id) or user_id
        run_phase_session_id(openviking_url, user_id, sid, args.verbose)
    elif args.phase == "recall":
        run_phase_recall(gateway_url, user_id, args.delay, args.verbose)

    if assertions:
        passed = sum(1 for a in assertions if a["ok"])
        failed = sum(1 for a in assertions if not a["ok"])
        total = len(assertions)
        console.print(f"\n[yellow]: {passed}/{total} [/yellow]")
        if failed:
            sys.exit(1)

    console.print("\n[yellow][/yellow]")


if __name__ == "__main__":
    main()
