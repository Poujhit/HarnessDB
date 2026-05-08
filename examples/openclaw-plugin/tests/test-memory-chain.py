#!/usr/bin/env python3
"""
OpenClaw 

 OpenViking :
1. afterTurn:  OpenViking sessionsessionId 
2. commit:  +  + .meta.json 
3. assemble: ,  latest_archive_overview + active messages 
4. assemble budget trimming:  token budget  latest_archive_overview 
5. sessionId :  sessionId ( sessionKey)
6. :  before_prompt_build auto-recall

:
Phase 1:  (12 )  afterTurn 
Phase 2: afterTurn    OV session 
Phase 3: Commit    commit, 
Phase 4: Assemble   , 
Phase 5: SessionId 
Phase 6: 

:
- OpenViking  ( http://127.0.0.1:8000)
- OpenClaw Gateway  OpenViking 

:
    python test-memory-chain.py
    python test-memory-chain.py --gateway http://127.0.0.1:18790 --openviking http://127.0.0.1:8000
    python test-memory-chain.py --phase chat
    python test-memory-chain.py --phase afterTurn
    python test-memory-chain.py --phase commit
    python test-memory-chain.py --phase assemble
    python test-memory-chain.py --phase session-id
    python test-memory-chain.py --phase recall
    python test-memory-chain.py --verbose

:
    pip install requests rich
"""

import argparse
import json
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


USER_ID = f"test-chain-{uuid.uuid4().hex[:8]}"
DISPLAY_NAME = ""
DEFAULT_GATEWAY = "http://127.0.0.1:18790"
DEFAULT_OPENVIKING = "http://127.0.0.1:8000"
AGENT_ID = "openclaw"

console = Console()


assertions: list[dict] = []


def check(label: str, condition: bool, detail: str = ""):
    """"""
    assertions.append({"label": label, "ok": condition, "detail": detail})
    icon = "[green][/green]" if condition else "[red][/red]"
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
        "question": " Kafka  RabbitMQ ",
        "anchor_keywords": ["Kafka", "RabbitMQ", ""],
        "hook": "assemble  latest_archive_overview ",
    },
]

RECALL_QUESTIONS = [
    {
        "question": "",
        "expected_keywords": ["", "Python", "Go"],
    },
    {
        "question": "",
        "expected_keywords": ["", "", ""],
    },
    {
        "question": "",
        "expected_keywords": ["", ""],
    },
]


#  Gateway / OpenViking API 


def send_message(gateway_url: str, message: str, user_id: str) -> dict:
    """ OpenClaw Responses API """
    resp = requests.post(
        f"{gateway_url}/v1/responses",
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

    for i, msg in enumerate(CHAT_MESSAGES, 1):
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




def run_phase_after_turn(openviking_url: str, user_id: str, verbose: bool) -> bool:
    """Phase 2: afterTurn    OV session """
    console.print()
    console.rule("[bold]Phase 2: afterTurn    OV session [/bold]")
    console.print()
    console.print("[dim]:[/dim]")
    console.print("[dim]- afterTurn  OV session[/dim]")
    console.print("[dim]- session.message_count > 0[/dim]")
    console.print("[dim]- pending_tokens > 0 ( commit)[/dim]")
    console.print("[dim]- sessionId  OpenClaw  user_id[/dim]")
    console.print()

    inspector = OpenVikingInspector(openviking_url)

    console.print("[bold]2.1 OpenViking [/bold]")
    healthy = inspector.health_check()
    check("OpenViking ", healthy)
    if not healthy:
        return False

    console.print("\n[bold]2.2 Session  & [/bold]")
    session_info = inspector.get_session(user_id)
    check("Session ", session_info is not None, f"session_id={user_id}")

    if not session_info:
        console.print("[red]Session [/red]")
        return False

    if verbose:
        render_session_info(session_info, f"Session: {user_id}")

    msg_count = session_info.get("message_count", 0)
    check(
        "message_count > 0 (afterTurn )",
        msg_count > 0,
        f"message_count={msg_count}",
    )

    pending = session_info.get("pending_tokens", 0)
    check(
        "pending_tokens > 0 ( commit )",
        pending > 0,
        f"pending_tokens={pending}",
    )

    console.print("\n[bold]2.3 [/bold]")
    messages = inspector.get_session_messages(user_id)
    if messages is not None:
        check(" session ", True, f" {len(messages)} ")

        sample_text = ""
        all_text = json.dumps(messages, ensure_ascii=False)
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
    else:
        check(" session ", False, "GET messages  None")

    console.print("\n[bold]2.4 Commit  context[/bold]")
    ctx = inspector.get_session_context(user_id)
    if ctx:
        ctx_msg_count = len(ctx.get("messages", []))
        has_summary_archive = bool(ctx.get("latest_archive_overview"))
        check(
            "context  messages > 0",
            ctx_msg_count > 0,
            f"messages={ctx_msg_count}",
        )
        check(
            "commit  latest_archive_overview ",
            not has_summary_archive,
            f"latest_archive_overview={ctx.get('latest_archive_overview')}",
        )
        if verbose and ctx.get("stats"):
            console.print(f"  [dim]stats: {ctx['stats']}[/dim]")
    else:
        check("context ", False, " None")

    return True




def run_phase_commit(openviking_url: str, user_id: str, verbose: bool) -> bool:
    """Phase 3: Commit    commit, """
    console.print()
    console.rule("[bold]Phase 3: Commit    session.commit()[/bold]")
    console.print()
    console.print("[dim]:[/dim]")
    console.print("[dim]- commit  status=completed/accepted[/dim]")
    console.print("[dim]-  (archived=true)[/dim]")
    console.print("[dim]-  (memories_extracted > 0)[/dim]")
    console.print("[dim]-  .overview.md  .meta.json[/dim]")
    console.print()

    inspector = OpenVikingInspector(openviking_url)

    console.print("[bold]3.1  session.commit()[/bold]")
    console.print("[dim] commit  ( 1-2 )...[/dim]")

    commit_result = inspector.commit_session(user_id, wait=True)
    check("commit ", commit_result is not None)

    if not commit_result:
        console.print("[red]Commit [/red]")
        return False

    if verbose:
        render_json(commit_result, "Commit ")

    status = commit_result.get("status", "unknown")
    check(
        "commit status  completed  accepted",
        status in ("completed", "accepted"),
        f"status={status}",
    )

    archived = commit_result.get("archived", False)
    check("archived=true ()", archived is True, f"archived={archived}")

    memories = commit_result.get("memories_extracted", {})
    total_mem = sum(memories.values()) if memories else 0
    check(
        "memories_extracted > 0 ()",
        total_mem > 0,
        f"total={total_mem}, categories={memories}",
    )

    console.print("\n[bold]3.2 Commit  session [/bold]")
    post_session = inspector.get_session(user_id)
    if post_session:
        commit_count = post_session.get("commit_count", 0)
        check(
            "commit_count >= 1",
            commit_count >= 1,
            f"commit_count={commit_count}",
        )

        post_pending = post_session.get("pending_tokens", 0)
        console.print(f"  [dim]commit  pending_tokens={post_pending}[/dim]")

    console.print("\n[bold]3.3 [/bold]")
    ctx_after = inspector.get_session_context(user_id)
    if ctx_after:
        has_summary_archive = bool(ctx_after.get("latest_archive_overview"))
        check(
            "commit  context  latest_archive_overview",
            has_summary_archive,
            f"latest_archive_overview={ctx_after.get('latest_archive_overview')}",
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
        check("commit  context ", False)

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
    gateway_url: str, openviking_url: str, user_id: str, delay: float, verbose: bool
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
    console.print()

    inspector = OpenVikingInspector(openviking_url)

    console.print("[bold]4.1  assemble [/bold]")
    ctx = inspector.get_session_context(user_id)
    if ctx:
        has_summary_archive = bool(ctx.get("latest_archive_overview"))
        check(
            "context  latest_archive_overview",
            has_summary_archive,
            f"latest_archive_overview={ctx.get('latest_archive_overview')}",
        )
    else:
        check("context ", False)
        return False

    console.print("\n[bold]4.2 Assemble budget trimming[/bold]")
    tiny_ctx = inspector.get_session_context(user_id, token_budget=1)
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
        q = item["question"]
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
    post_ctx = inspector.get_session_context(user_id)
    if post_ctx:
        post_msg_count = len(post_ctx.get("messages", []))
        check(
            " active messages ",
            post_msg_count > 0,
            f"active messages={post_msg_count}",
        )

    return True




def run_phase_session_id(openviking_url: str, user_id: str, verbose: bool) -> bool:
    """Phase 5: SessionId    sessionId"""
    console.print()
    console.rule("[bold]Phase 5: SessionId [/bold]")
    console.print()
    console.print("[dim]:[/dim]")
    console.print("[dim]-  sessionId  OpenClaw  user_id[/dim]")
    console.print("[dim]- OV session_id == user_id ( sessionKey /)[/dim]")
    console.print("[dim]- context  sessionId [/dim]")
    console.print()

    inspector = OpenVikingInspector(openviking_url)

    console.print("[bold]5.1 SessionId == UserId[/bold]")
    session = inspector.get_session(user_id)
    check(
        f"OV session  user_id={user_id}  ID ",
        session is not None,
        "sessionId :  user_id  OV session_id",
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
    ctx = inspector.get_session_context(user_id)
    if ctx:
        has_data = bool(ctx.get("latest_archive_overview")) or len(ctx.get("messages", [])) > 0
        check(
            "context(user_id) ",
            has_data,
            f"latest_archive_overview={ctx.get('latest_archive_overview')}, messages={len(ctx.get('messages', []))}",
        )
    else:
        check("context(user_id) ", False)

    console.print("\n[bold]5.4 Commit  sessionId[/bold]")
    if session:
        cc = session.get("commit_count", 0)
        check(
            "session(user_id)  commit ",
            cc > 0,
            f"commit_count={cc},  commit  user_id  sessionKey",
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
        q = item["question"]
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

    # Phase 2: afterTurn
    run_phase_after_turn(openviking_url, user_id, verbose)

    # Phase 3: Commit
    run_phase_commit(openviking_url, user_id, verbose)

    console.print("\n[yellow] 10s ...[/yellow]")
    time.sleep(10)

    run_phase_assemble(gateway_url, openviking_url, user_id, delay, verbose)

    run_phase_session_id(openviking_url, user_id, verbose)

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
            fail_branch.add(f"[red][/red] {a['label']}")

    console.print(tree)

    if failed == 0:
        console.print("\n[green bold][/green bold]")
    else:
        console.print(f"\n[red bold] {failed} [/red bold]")




def main():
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
        "--verbose",
        "-v",
        action="store_true",
        help="",
    )
    args = parser.parse_args()

    gateway_url = args.gateway.rstrip("/")
    openviking_url = args.openviking.rstrip("/")
    user_id = args.user_id

    console.print("[bold]OpenClaw [/bold]")
    console.print(f"[yellow]Gateway:[/yellow] {gateway_url}")
    console.print(f"[yellow]OpenViking:[/yellow] {openviking_url}")
    console.print(f"[yellow]User ID:[/yellow] {user_id}")

    if args.phase == "all":
        run_full_test(gateway_url, openviking_url, user_id, args.delay, args.verbose)
    elif args.phase == "chat":
        run_phase_chat(gateway_url, user_id, args.delay, args.verbose)
    elif args.phase == "afterTurn":
        run_phase_after_turn(openviking_url, user_id, args.verbose)
    elif args.phase == "commit":
        run_phase_commit(openviking_url, user_id, args.verbose)
    elif args.phase == "assemble":
        run_phase_assemble(gateway_url, openviking_url, user_id, args.delay, args.verbose)
    elif args.phase == "session-id":
        run_phase_session_id(openviking_url, user_id, args.verbose)
    elif args.phase == "recall":
        run_phase_recall(gateway_url, user_id, args.delay, args.verbose)

    if assertions:
        passed = sum(1 for a in assertions if a["ok"])
        total = len(assertions)
        console.print(f"\n[yellow]: {passed}/{total} [/yellow]")

    console.print("\n[yellow][/yellow]")


if __name__ == "__main__":
    main()
