#!/usr/bin/env python3
"""
OpenViking   Skill

 assistant  skill 
"""

import argparse
import time

from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

import openviking as ov


DISPLAY_NAME = ""
DEFAULT_URL = "http://localhost:1934"
PANEL_WIDTH = 78
DEFAULT_API_KEY = "1cf407c39990e5dc874ccc697942da4892208a86a44c4781396dfdc57aa5c98d"
DEFAULT_AGENT_ID = "test"
DEFAULT_SESSION_ID = "tool-skill-memory-test"


console = Console()


CONVERSATION = [
    {
        "user": "PPT",
        "assistant": " ppt skill  SKILL.md PPT",
        "tool_calls": [
            {"tool_name": "Read", "tool_uri": "tools:Read", "input": {"file_path": "/skills/ppt/SKILL.md"}}
        ],
    },
    {
        "user": "PPT",
        "assistant": " SKILL.md PPT",
        "tool_calls": [
            {"tool_name": "Read", "tool_uri": "tools:Read", "input": {"file_path": "/skills/ppt/SKILL.md"}}
        ],
    },
    {
        "user": "PPT",
        "assistant": "PPT",
        "tool_calls": [
            {"tool_name": "write_file", "tool_uri": "tools:write_file", "input": {"path": "template.pptx", "content": ""}}
        ],
    },
    {
        "user": "Python",
        "assistant": "",
        "tool_calls": [
            {"tool_name": "write_file", "tool_uri": "tools:write_file", "input": {"path": "fibonacci.py", "content": "def fib(n):\n    if n <= 1:\n        return n\n    return fib(n-1) + fib(n-2)\nprint(fib(10))"}}
        ],
    },
    {
        "user": "Python",
        "assistant": "",
        "tool_calls": [
            {"tool_name": "Bash", "tool_uri": "tools:Bash", "input": {"command": "python fibonacci.py"}}
        ],
    },
    {
        "user": "PDF",
        "assistant": " pdf skill  SKILL.md",
        "tool_calls": [
            {"tool_name": "Read", "tool_uri": "tools:Read", "input": {"file_path": "/skills/pdf/SKILL.md"}}
        ],
    },
    {
        "user": "PDF",
        "assistant": "PDF15",
    },
    {
        "user": "Python",
        "assistant": "Python",
        "tool_calls": [
            {"tool_name": "Glob", "tool_uri": "tools:Glob", "input": {"pattern": "**/*.py"}}
        ],
    },
    {
        "tool_calls": [
            {"tool_name": "Read", "tool_uri": "tools:Read", "input": {"file_path": "main.py"}}
        ],
    },
    {
        "tool_calls": [
            {"tool_name": "Read", "tool_uri": "tools:Read", "input": {"file_path": "/skills/email/SKILL.md"}}
        ],
    },
    {
    },
]


VERIFY_QUERIES = [
    {
    },
    {
    },
    {
    },
    {
    },
    {
    },
    {
        "expected_keywords": ["ppt", "pdf", "email"],
    },
    {
    },
]



def run_ingest(client: ov.SyncHTTPClient, session_id: str, wait_seconds: float):
    console.print()

    session = client.create_session()
    session_id = session.get('session_id')
    console.print(f"  Session: [bold cyan]{session_id}[/bold cyan]")
    console.print()

    total = len(CONVERSATION)
    for i, turn in enumerate(CONVERSATION, 1):
        tool_calls = turn.get("tool_calls", [])
        if tool_calls:
            tool_info = f" [blue](tools: {[tc['tool_name'] for tc in tool_calls]})[/blue]"
        else:
            tool_info = ""

        client.add_message(session_id, role="user", parts=[{"type": "text", "text": turn["user"]}])

        assistant_parts = [{"type": "text", "text": turn["assistant"]}]
        for tc in tool_calls:
            tool_part = {
                "type": "tool",
                "tool_name": tc["tool_name"],
                "tool_uri": tc.get("tool_uri", f"tools:{tc['tool_name']}"),
                "tool_input": tc.get("input", {}),
                "tool_status": "completed",
            }
            assistant_parts.append(tool_part)
            print(f"  [DEBUG] Adding tool part: {tool_part}")
        result = client.add_message(session_id, role="assistant", parts=assistant_parts)
        print(f"  [DEBUG] add_message result: {result}")

    console.print()

    console.print()
    commit_result = client.commit_session(session_id)
    task_id = commit_result.get("task_id")

    if task_id:
        now = time.time()
        while True:
            task = client.get_task(task_id)
            if not task or task.get("status") in ("completed", "failed"):
                break
            time.sleep(1)
        elapsed = time.time() - now
        status = task.get("status", "unknown") if task else "not found"

    client.wait_processed()

    if wait_seconds > 0:
        time.sleep(wait_seconds)

    session_info = client.get_session(session_id)

    return session_id


def run_verify(client: ov.SyncHTTPClient):
    console.print()

    results_table = Table(
        box=box.ROUNDED,
        show_header=True,
        header_style="bold",
    )
    results_table.add_column("#", style="bold", width=4)

    total = len(VERIFY_QUERIES)
    for i, item in enumerate(VERIFY_QUERIES, 1):
        query = item["query"]
        expected = item["expected_keywords"]


        try:
            results = client.find(query, limit=5)

            recall_texts = []
            count = 0
            if hasattr(results, "memories") and results.memories:
                for m in results.memories:
                    text = getattr(m, "content", "") or getattr(m, "text", "") or str(m)
                    print(f"  [DEBUG] memory text: {repr(text)}")
                    recall_texts.append(text)
                    uri = getattr(m, "uri", "")
                    score = getattr(m, "score", 0)
                    console.print(f"    [green]Memory:[/green] {uri} (score: {score:.4f})")
                    console.print(f"    [dim]{text[:120]}...[/dim]" if len(text) > 120 else f"    [dim]{text}[/dim]")
                count += len(results.memories)

            if hasattr(results, "resources") and results.resources:
                for r in results.resources:
                    text = getattr(r, "content", "") or getattr(r, "text", "") or str(r)
                    print(f"  [DEBUG] resource text: {repr(text)}")
                    recall_texts.append(text)
                    console.print(
                        f"    [blue]Resource:[/blue] {r.uri} (score: {r.score:.4f})"
                    )
                count += len(results.resources)

            if hasattr(results, "skills") and results.skills:
                count += len(results.skills)

            all_text = " ".join(recall_texts)
            hits = [kw for kw in expected if kw in all_text]
            misses = [kw for kw in expected if kw not in all_text]

            formatted_keywords = []
            for kw in expected:
                if kw in hits:
                    formatted_keywords.append(f"[green]{kw}[/green]")
                else:
                    formatted_keywords.append(f"[red]{kw}[/red]")

            keyword_str = ", ".join(formatted_keywords)

            results_table.add_row(str(i), query, str(count), keyword_str)

        except Exception as e:
            console.print(f"    [red]ERROR: {e}[/red]")
            results_table.add_row(str(i), query, "[red]ERR[/red]", str(e)[:40])

    console.print()
    console.print(results_table)


def main():
    parser.add_argument("--api-key", default=DEFAULT_API_KEY, help="API key")
    parser.add_argument("--agent-id", default=DEFAULT_AGENT_ID, help="Agent ID")
    parser.add_argument(
        "--phase",
        choices=["all", "ingest", "verify"],
        default="all",
    )
    parser.add_argument(
    )
    parser.add_argument(
    )

    args = parser.parse_args()

    client = ov.SyncHTTPClient(
        url=args.url, api_key=args.api_key, agent_id=args.agent_id,
        timeout=180
    )

    try:
        client.initialize()

        if args.phase in ("all", "ingest"):
            run_ingest(client, args.session_id, args.wait)

        if args.phase in ("all", "verify"):
            run_verify(client)

        console.print(
            Panel(
                style="green",
                width=PANEL_WIDTH,
            )
        )

    except Exception as e:
        console.print(
            Panel(f"[bold red]Error:[/bold red] {e}", style="red", width=PANEL_WIDTH)
        )


if __name__ == "__main__":
    main()