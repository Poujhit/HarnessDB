#!/usr/bin/env python3
"""
OpenViking   

1. isolate_user_scope_by_agent:  user agent 
2. isolate_agent_scope_by_user:  agent user 


  python test_group_chat.py
  python test_group_chat.py --mode ff
  python test_group_chat.py --account test-ff
"""

import argparse
import time
from datetime import datetime

import httpx
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

import openviking as ov


DEFAULT_URL = "http://localhost:1934"
PANEL_WIDTH = 80

console = Console()


#


CONVERSATION_1 = [
    {"role_id": "alice", "role": "user", "content": "123456"},
    {"role_id": "agent-a", "role": "assistant", "content": ""},
    {"role_id": "alice", "role": "user", "content": " Agent A"},
    {"role_id": "agent-a", "role": "assistant", "content": " Agent A"},
]

CONVERSATION_2 = [
    {"role_id": "alice", "role": "user", "content": ""},
    {"role_id": "agent-b", "role": "assistant", "content": ""},
    {"role_id": "alice", "role": "user", "content": " Agent B"},
    {"role_id": "agent-b", "role": "assistant", "content": " Agent B"},
]

CONVERSATION_3 = [
    {"role_id": "alice", "role": "user", "content": " Agent A"},
    {"role_id": "agent-a", "role": "assistant", "content": " Agent A"},
]




CONVERSATION = CONVERSATION_1 + CONVERSATION_2 + CONVERSATION_3


def run_ingest(client: ov.SyncHTTPClient, session_id_prefix: str):
    """ commit trace_id """
    console.print()
    console.rule("[bold] commit[/bold]")

    session_time = datetime(2023, 4, 2, 14, 30)
    session_time_str = session_time.isoformat()

    trace_ids = []

    all_conversations = [
        ("1: alice + agent-a", CONVERSATION_1),
        ("2: alice + agent-b", CONVERSATION_2),
        ("3: bob + agent-a", CONVERSATION_3),
    ]

    for conv_name, conv_data in all_conversations:
        console.print(f"\n  --- {conv_name} ---")
        session = client.create_session()
        session_id = session.get("session_id")
        console.print(f"    Session: {session_id}")

        total = len(conv_data)
        for i, msg in enumerate(conv_data, 1):
            role_id = msg.get("role_id")
            console.print(f"    [{i}/{total}]  (role_id={role_id})")
            client.add_message(
                session_id,
                role=msg["role"],
                content=msg["content"],
                created_at=session_time_str,
                role_id=role_id,
            )

        console.print(f"     {total} ...")
        commit_result = client.commit_session(session_id)
        trace_id = commit_result.get("trace_id", "N/A")
        task_id = commit_result.get("task_id")
        trace_ids.append(trace_id)
        console.print(f"    Commit: task_id={task_id or 'N/A'}, trace_id={trace_id}")

    return session_id_prefix, trace_ids, task_id




def verify_isolation(url: str, api_key: str, account: str):
    """"""
    console.print()
    console.rule("[bold][/bold]")

    test_cases = [
        ("", True, "alice", "agent-a", "alice+agent-a "),
        ("", False, "alice", "agent-b", "alice+agent-b "),
        ("", False, "alice", "agent-a", "alice+agent-a "),

        ("", True, "alice", "agent-a", "alice+agent-a  agent-a  soul"),
        ("", False, "alice", "agent-b", "alice+agent-b  agent-a  soul"),
        ("", False, "alice", "agent-b", "alice+agent-b  agent-a  soul"),

        ("", True, "alice", "agent-b", "alice+agent-b  agent-b  soul"),
        ("", False, "alice", "agent-a", "alice+agent-a  agent-b  soul"),
    ]

    results_table = Table(
        title=f"account={account}",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold",
    )
    results_table.add_column("", style="cyan", width=10)
    results_table.add_column("", style="yellow", width=8)
    results_table.add_column("", style="magenta", width=14)
    results_table.add_column("", style="green", width=6)
    results_table.add_column("", max_width=35)

    for query, expect_found, search_user, search_agent, desc in test_cases:
        sc = ov.SyncHTTPClient(
            url=url,
            api_key=api_key,
            account=account,
            user=search_user,
            agent_id=search_agent,
            timeout=180,
        )
        sc.initialize()

        results = sc.find(query, limit=5)
        found = False
        if hasattr(results, "memories") and results.memories:
            for m in results.memories:
                content = getattr(m, "content", "") or ""
                uri = getattr(m, "uri", "") or ""
                text = content or uri
                if query in text:
                    found = True

        sc.close()

        status = "" if found == expect_found else ""
        results_table.add_row(
            query,
            "" if expect_found else "",
            f"{search_user}+{search_agent}",
            status,
            desc,
        )

    console.print()
    console.print(results_table)




def run_test_for_account(account: str, url: str, root_key: str, wait: float) -> list:
    console.print(Panel(
        f"[bold cyan] Account: {account}[/bold cyan]",
        style="magenta",
        width=PANEL_WIDTH,
    ))

    client = ov.SyncHTTPClient(
        url=url,
        api_key=root_key,
        account=account,
        user="admin",
        agent_id="default",
        timeout=180,
    )
    client.initialize()

    console.print("  [yellow]/...[/yellow]")
    isolate_user = "test-tf" in account or "test-tt" in account
    isolate_agent = "test-ft" in account or "test-tt" in account

    try:
        with httpx.Client() as http:
            resp = http.post(
                f"{url}/api/v1/admin/accounts",
                headers={"X-API-Key": root_key, "Content-Type": "application/json"},
                json={
                    "account_id": account,
                    "admin_user_id": "admin",
                    "isolate_user_scope_by_agent": isolate_user,
                    "isolate_agent_scope_by_user": isolate_agent,
                },
            )
            if resp.status_code == 200:
                console.print(f"    -  {account}  (user={isolate_user}, agent={isolate_agent})")
            elif "already exists" in resp.text:
                console.print(f"    -  {account} ")
            else:
                console.print(f"    -  {account}: {resp.text[:50]}")
    except Exception as e:
        console.print(f"    - : {e}")

    try:
        console.print("  [yellow] alice, bob...[/yellow]")
        for user_id in ["alice", "bob"]:
            try:
                client.admin_register_user(account, user_id, "user")
                console.print(f"    - {user_id} registered")
            except Exception as e:
                if "already exists" in str(e):
                    console.print(f"    - {user_id} already exists")
                else:
                    console.print(f"    - {user_id}: {e}")

        session_id, trace_ids, task_id = run_ingest(client, f"test-{account}")

        if task_id:
            console.print(f"\n  [yellow] (task_id={task_id})...[/yellow]")
            start_time = time.time()
            while True:
                task = client.get_task(task_id)
                if not task or task.get("status") in ("completed", "failed"):
                    break
                time.sleep(1)
            elapsed = time.time() - start_time
            status = task.get("status", "unknown") if task else "not found"
            console.print(f"  [green] {status} {elapsed:.2f}s[/green]")

        console.print(f"  [yellow]...[/yellow]")
        client.wait_processed()

        verify_isolation(url, root_key, account)

    except Exception as e:
        console.print(f"  [red]Error: {e}[/red]")
        import traceback
        traceback.print_exc()
        return []

    finally:
        client.close()

    return trace_ids




def main():
    parser = argparse.ArgumentParser(description=" - ")
    parser.add_argument("--url", default=DEFAULT_URL, help="Server URL")
    parser.add_argument("--root-key", default="default", help="Root API Key (: default)")
    parser.add_argument("--mode", choices=["all", "ff", "ft", "tf", "tt"], default="all",
                        help=": all=4, ff/ft/tf/tt=")
    parser.add_argument("--account", default=None,
                        help=" account  --mode")
    parser.add_argument("--wait", type=float, default=5.0, help="")
    args = parser.parse_args()

    console.print(Panel(
        "[bold]OpenViking [/bold]\n"
        f"Server: {args.url}",
        style="magenta",
        width=PANEL_WIDTH,
    ))

    default_accounts = ["test-ff", "test-ft", "test-tf", "test-tt"]
    if args.account:
        accounts = [args.account]
    elif args.mode == "all":
        accounts = default_accounts
    else:
        accounts = [f"test-{args.mode}"]

    all_trace_ids = {}
    for account in accounts:
        trace_ids = run_test_for_account(account, args.url, args.root_key, args.wait)
        all_trace_ids[account] = trace_ids
        console.print()

    trace_info = "\n".join(f"  {acc}: {', '.join(tids)}" for acc, tids in all_trace_ids.items() if tids)
    console.print(Panel(
        f"[bold green]![/bold green]\n\n"
        f"Trace IDs:\n{trace_info}\n\n"
        "\n"
        "  ff: isolate_user=F, isolate_agent=F    ()\n"
        "  ft: isolate_user=F, isolate_agent=T  3  ( agent)\n"
        "  tf: isolate_user=T, isolate_agent=F  3  ( user)\n"
        "  tt: isolate_user=T, isolate_agent=T    ()",
        style="green",
        width=PANEL_WIDTH,
    ))


if __name__ == "__main__":
    main()