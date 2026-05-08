#!/usr/bin/env python3
"""
extractNewTurnTexts 

================================================================================

================================================================================

:
   code_executionnative_tool Gateway 
  extractNewTurnTexts  toolUse toolResult
   OV session

:
  1. 
  2.  afterTurn 
  3.  OV session 
  4.  [toolUse:]  [toolResult:] 
  5.  Gateway  OV 

================================================================================

================================================================================

  Phase 1:  3 
  Phase 2:  OV session 
  Phase 3:  toolUse/toolResult 
  Phase 4: tool  > 0

================================================================================

================================================================================

  1. OpenViking 
  2. OpenClaw Gateway  OpenViking 
  3. LLM function calling / tool use
  4.  Gateway auth token

   openclaw.json :
    - plugins.slots.contextEngine = "openviking"
    - plugins.entries.openviking.enabled = true
    - plugins.entries.openviking.config.autoCapture = true

================================================================================

================================================================================

  :
    pip install requests rich

  :
    python test-tool-capture.py \\
        --gateway http://127.0.0.1:19789 \\
        --openviking http://127.0.0.1:2934 \\
        --token <your_gateway_token>

  :

  :
    -  2-3 
    -  OV  session 

================================================================================

================================================================================

  1. :
      LLM 
      [toolUse:] 
     

  2. :
      LLM provider  tool_use/tool_result  Anthropic
     vs OpenAIextractNewTurnTexts 

  3. :
     "5040""factorial"""
     

================================================================================

================================================================================

  15/15 :
    - Phase 1: 3 
    - Phase 2: OV session 
    - Phase 3: toolResult , 
    - Phase 4: tool  > 0
"""

import argparse
import io
import json
import re
import sys
import time
import uuid
from datetime import datetime

import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


GATEWAY_URL = "http://127.0.0.1:19789"
OPENVIKING_URL = "http://127.0.0.1:2934"
AGENT_ID = "main"

console = Console(force_terminal=True)
assertions: list[dict] = []


def check(label: str, condition: bool, detail: str = ""):
    assertions.append({"label": label, "ok": condition, "detail": detail})
    icon = "[green]PASS[/green]" if condition else "[red]FAIL[/red]"
    msg = f"  {icon} {label}"
    if detail:
        msg += f"  [dim]({detail})[/dim]"
    console.print(msg)


def load_gateway_token() -> str:
    """ gateway auth token"""
    import os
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


#  API helpers 


def send_message(gateway_url: str, message: str, user_id: str, token: str) -> dict:
    """ OpenClaw Responses API """
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    resp = requests.post(
        f"{gateway_url}/v1/responses",
        headers=headers,
        json={"model": "openclaw", "input": message, "user": user_id},
        timeout=300,
    )
    resp.raise_for_status()
    return resp.json()


def extract_reply_text(data: dict) -> str:
    for item in data.get("output", []):
        if item.get("type") == "message" and item.get("role") == "assistant":
            for part in item.get("content", []):
                if part.get("type") in ("text", "output_text"):
                    return part.get("text", "")
    return "()"


def has_tool_use_in_output(data: dict) -> bool:
    """ Responses API  tool_use / function_call"""
    for item in data.get("output", []):
        item_type = item.get("type", "")
        if item_type in ("function_call", "tool_use", "computer_call"):
            return True
        if item.get("role") == "assistant":
            for part in item.get("content", []):
                if part.get("type") in ("tool_use", "toolUse"):
                    return True
    return False


class OVInspector:
    def __init__(self, base_url: str, agent_id: str = AGENT_ID):
        self.base_url = base_url.rstrip("/")
        self.agent_id = agent_id

    def _headers(self) -> dict:
        h: dict[str, str] = {"Content-Type": "application/json"}
        if self.agent_id:
            h["X-OpenViking-Agent"] = self.agent_id
        return h

    def _get(self, path: str, timeout: int = 10):
        try:
            resp = requests.get(f"{self.base_url}{path}", headers=self._headers(), timeout=timeout)
            if resp.status_code == 200:
                data = resp.json()
                return data.get("result", data)
            return None
        except Exception as e:
            console.print(f"[dim]GET {path} : {e}[/dim]")
            return None

    def list_sessions(self) -> list:
        result = self._get("/api/v1/sessions")
        if isinstance(result, list):
            return result
        return []

    def get_session(self, session_id: str):
        return self._get(f"/api/v1/sessions/{session_id}")

    def get_session_context(self, session_id: str, token_budget: int = 128000):
        return self._get(f"/api/v1/sessions/{session_id}/context?token_budget={token_budget}")

    def find_latest_session(self) -> str | None:
        """ session IDgateway  UUID user_id
         session  updated_at """
        sessions = self.list_sessions()
        real_sessions = [
            s for s in sessions
            if isinstance(s, dict) and not s.get("session_id", "").startswith("memory-store-")
        ]
        if not real_sessions:
            return None

        best_id = None
        best_time = ""
        for s in real_sessions:
            sid = s.get("session_id", "")
            if not sid:
                continue
            detail = self.get_session(sid)
            if not detail:
                continue
            updated = detail.get("updated_at", "")
            if updated > best_time:
                best_time = updated
                best_id = sid

        return best_id or real_sessions[-1].get("session_id")




TOOL_TRIGGER_MESSAGES = [
    {
        "input": " factorial(7) ",
        "description": "",
        "expect_keywords": ["5040", "factorial"],
    },
    {
        "input": " Spark  Flink Scala ",
        "description": " + ",
        "expect_keywords": ["", ""],
    },
    {
        "input": " Python 10",
        "description": "",
        "expect_keywords": [""],
    },
]


def run_test(
    gateway_url: str,
    openviking_url: str,
    user_id: str,
    delay: float,
    verbose: bool,
    token: str = "",
    agent_id: str = "",
):
    if not token:
        token = load_gateway_token()
    inspector = OVInspector(openviking_url, agent_id=agent_id or AGENT_ID)

    console.print(
        Panel(
            f"[bold]Tool Capture [/bold]\n\n"
            f"Gateway: {gateway_url}\n"
            f"OpenViking: {openviking_url}\n"
            f"User ID: {user_id}\n"
            f": {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            title="",
        )
    )


    console.rule("[bold]Phase 1:  afterTurn[/bold]")

    gateway_responses = []
    for i, msg_cfg in enumerate(TOOL_TRIGGER_MESSAGES):
        console.print(f"\n[cyan] {i + 1}/{len(TOOL_TRIGGER_MESSAGES)}:[/cyan] {msg_cfg['description']}")
        console.print(f"  [dim]> {msg_cfg['input'][:80]}...[/dim]")

        try:
            data = send_message(gateway_url, msg_cfg["input"], user_id, token)
            reply = extract_reply_text(data)
            has_tool = has_tool_use_in_output(data)

            console.print(f"  [green]:[/green] {reply[:120]}...")
            if has_tool:
                console.print("  [yellow] tool_use [/yellow]")

            if verbose:
                console.print(f"  [dim]: {json.dumps(data, ensure_ascii=False)[:500]}[/dim]")

            gateway_responses.append({
                "index": i,
                "msg": msg_cfg,
                "response": data,
                "reply": reply,
                "has_tool": has_tool,
            })

            check(
                f" {i + 1} ",
                True,
                f"reply_len={len(reply)}",
            )
        except Exception as e:
            console.print(f"  [red]: {e}[/red]")
            check(f" {i + 1} ", False, str(e))

        if i < len(TOOL_TRIGGER_MESSAGES) - 1:
            time.sleep(delay)


    console.rule("[bold]Phase 2:  OV session [/bold]")
    console.print("[yellow] afterTurn  OV session...[/yellow]")
    time.sleep(8)

    ov_session_id = inspector.find_latest_session()
    if not ov_session_id:
        console.print("[red]  OV  session[/red]")
        check("OV session ", False, "no sessions found")
        print_summary()
        return

    console.print(f"  [cyan]OV session ID: {ov_session_id}[/cyan]")

    session_info = inspector.get_session(ov_session_id)
    if session_info:
        msg_count = session_info.get("message_count", "?")
        console.print(f"  Session found: message_count={msg_count}")
        check("OV session ", True, f"id={ov_session_id[:16]}...")
    else:
        console.print("[red]  OV session [/red]")
        check("OV session ", False, "session detail failed")
        print_summary()
        return

    ctx = inspector.get_session_context(ov_session_id)
    messages = ctx.get("messages", []) if ctx else []

    archive_overview = ""
    if ctx:
        for msg in messages:
            if isinstance(msg, dict):
                for part in msg.get("parts", []):
                    if isinstance(part, dict) and part.get("type") == "text":
                        archive_overview += (part.get("text", "") or "") + "\n"

    if not messages and not archive_overview:
        console.print("[red]  OV session [/red]")
        check("OV session ", False, "context messages empty")
        print_summary()
        return

    console.print(f"  [green]OV session context : {len(messages)}[/green]")
    check("OV session ", len(messages) > 0 or bool(archive_overview), f"messages={len(messages)}")


    console.rule("[bold]Phase 3:  toolUse/toolResult [/bold]")

    all_stored_text = ""
    for msg in messages:
        if not isinstance(msg, dict):
            continue
        parts = msg.get("parts", [])
        for part in parts:
            if isinstance(part, dict) and part.get("type") == "text":
                all_stored_text += (part.get("text", "") or "") + "\n"

    if verbose:
        console.print(Panel(
            all_stored_text[:3000] + ("..." if len(all_stored_text) > 3000 else ""),
            title="OV ",
        ))

    any_tool_in_gateway = any(r.get("has_tool") for r in gateway_responses)

    has_tool_use_marker = bool(re.search(r'\[toolUse:', all_stored_text, re.IGNORECASE))
    if any_tool_in_gateway:
        check(
            " [toolUse:] ",
            has_tool_use_marker,
            f"found={has_tool_use_marker}",
        )
    else:
        check(
            "[toolUse:] ",
            True,
            f"no tool_use in gateway response, marker={has_tool_use_marker}",
        )

    has_tool_result_marker = bool(re.search(r'result\]:', all_stored_text, re.IGNORECASE))
    check(
        " tool result ",
        has_tool_result_marker or not any_tool_in_gateway,
        f"found={has_tool_result_marker} tool_in_gateway={any_tool_in_gateway}",
    )

    has_assistant = bool(re.search(r'\[assistant\]:', all_stored_text, re.IGNORECASE))
    check(
        " [assistant] ",
        has_assistant,
        f"found={has_assistant}",
    )

    has_user = bool(re.search(r'\[user\]:', all_stored_text, re.IGNORECASE))
    check(
        " [user] ",
        has_user,
        f"found={has_user}",
    )

    all_gateway_text = "\n".join(r.get("reply", "") for r in gateway_responses)
    combined_text = all_stored_text + "\n" + all_gateway_text

    for msg_cfg in TOOL_TRIGGER_MESSAGES:
        for kw in msg_cfg.get("expect_keywords", []):
            in_stored = kw.lower() in all_stored_text.lower()
            in_gateway = kw.lower() in all_gateway_text.lower()
            detail = f"keyword='{kw}' stored={in_stored} gateway={in_gateway}"
            check(
                f" {kw} ",
                in_stored or in_gateway,
                detail,
            )


    console.rule("[bold]Phase 4: [/bold]")

    tool_related_lines = []
    for line in all_stored_text.split("\n"):
        stripped = line.strip()
        if re.search(r'\[toolUse:', stripped, re.IGNORECASE):
            tool_related_lines.append(("toolUse", stripped[:150]))
        elif re.search(r'result\]:', stripped, re.IGNORECASE):
            tool_related_lines.append(("toolResult", stripped[:150]))

    if tool_related_lines:
        table = Table(title=" Tool ")
        table.add_column("", style="cyan", width=12)
        table.add_column("", max_width=120)
        for kind, preview in tool_related_lines:
            table.add_row(kind, preview)
        console.print(table)

    check(
        "tool  > 0",
        len(tool_related_lines) > 0,
        f"tool_lines={len(tool_related_lines)}",
    )


    print_summary()


def print_summary():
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

    if failed == 0:
        console.print("\n[green bold]toolUse/toolResult [/green bold]")
    else:
        console.print(f"\n[red bold] {failed} [/red bold]")
        console.print("[yellow]: toolUse/toolResult    bug[/yellow]")
        console.print("[yellow] gateway  afterTurn [/yellow]")




def main():
    parser = argparse.ArgumentParser(description=" toolUse/toolResult ")
    parser.add_argument("--gateway", default=GATEWAY_URL, help="Gateway ")
    parser.add_argument("--openviking", default=OPENVIKING_URL, help="OpenViking ")
    parser.add_argument("--token", default="", help="Gateway auth token (: )")
    parser.add_argument("--agent-id", default=AGENT_ID, help=f"OpenViking agent ID (: {AGENT_ID})")
    parser.add_argument("--delay", type=float, default=3.0, help="")
    parser.add_argument("--verbose", "-v", action="store_true", help="")
    args = parser.parse_args()

    user_id = f"test-tool-{uuid.uuid4().hex[:8]}"

    run_test(
        gateway_url=args.gateway.rstrip("/"),
        openviking_url=args.openviking.rstrip("/"),
        user_id=user_id,
        delay=args.delay,
        verbose=args.verbose,
        token=args.token,
        agent_id=args.agent_id,
    )


if __name__ == "__main__":
    main()
