#!/usr/bin/env python3
"""
OpenClaw Plugin   : 

 OpenClaw Gateway  Responses API (/v1/responses) 
 OpenViking  agent 
 before_prompt_build afterTurn

: OpenClaw  Responses API openclaw.config.json  gateways :

    {
      "type": "openresponses-http",
      "port": 18789
    }

 OpenClaw  /v1/responses 

:
    python demo-memory-ajie.py
    python demo-memory-ajie.py --gateway http://127.0.0.1:18789
    python demo-memory-ajie.py --phase chat
    python demo-memory-ajie.py --phase verify

:
    pip install requests rich
"""

import argparse
import time

import requests
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table


USER_ID = "ajie"
DISPLAY_NAME = ""
DEFAULT_GATEWAY = "http://127.0.0.1:18789"

console = Console()


CHAT_MESSAGES = [
    "",
    " Redis  DB  DB ",
    " MySQL  create_time  user_id  2  50 ",
    " Kafka  Kafka Kafka 30 ",
    " Spring Boot Redis MySQL Kafka Kubernetes  Prometheus + Grafana ",
    " 9  15  review code IntelliJ IDEA ",
    " Redis  10  10  MySQL ",
    "Redis  Redis  MySQL",
    " Kafka  Kafka ",
    "",
]


VERIFY_QUESTIONS = [
    {
        "question": "",
        "expected": "Redis MySQL Kafka ",
    },
    {
        "question": "",
        "expected": "Spring BootRedisMySQLKafkaK8sPrometheus + Grafana",
    },
    {
        "question": "",
        "expected": "Redis MySQL ",
    },
    {
        "question": "",
        "expected": "/review IDEA",
    },
    {"question": "", "expected": "Redis  MySQL"},
]




def send_message(gateway_url, message, user_id, previous_messages=None):
    """ OpenClaw Responses API """
    input_data = message
    resp = requests.post(
        f"{gateway_url}/v1/responses",
        json={"model": "openclaw", "input": input_data, "user": user_id},
        timeout=300,
    )
    resp.raise_for_status()
    return resp.json()


def extract_reply_text(data):
    """ Responses API """
    for item in data.get("output", []):
        if item.get("type") == "message" and item.get("role") == "assistant":
            for part in item.get("content", []):
                if part.get("type") in ("text", "output_text"):
                    return part.get("text", "")
    return "()"


def render_reply(text):
    """ rich """
    lines = text.split("\n")
    if len(lines) > 30:
        text = "\n".join(lines[:30]) + f"\n\n... ( {len(lines)} )"
    console.print(Panel(Markdown(text), title="[green][/green]", border_style="green"))




def run_chat(gateway_url, delay):
    console.print()
    console.rule(f"[bold]Phase 1:   {DISPLAY_NAME} ({len(CHAT_MESSAGES)} )[/bold]")
    console.print(f"[yellow]:[/yellow] {DISPLAY_NAME} (user={USER_ID})")
    console.print(f"[yellow]Gateway:[/yellow] {gateway_url}")
    console.print(f"[yellow]:[/yellow] {delay}s")

    total = len(CHAT_MESSAGES)
    ok = fail = 0
    messages = []

    for i, msg in enumerate(CHAT_MESSAGES, 1):
        console.rule(f"[dim]{i}/{total}[/dim]", style="dim")
        console.print(
            Panel(msg, title=f"[bold cyan] [{i}/{total}][/bold cyan]", border_style="cyan")
        )
        try:
            data = send_message(gateway_url, msg, USER_ID, messages if messages else None)
            reply = extract_reply_text(data)
            messages.append({"role": "user", "content": msg})
            messages.append({"role": "assistant", "content": reply})
            render_reply(reply)
            ok += 1
        except Exception as e:
            console.print(f"[red][ERROR][/red] {e}")
            fail += 1
        if i < total:
            time.sleep(delay)

    console.print()
    console.print(f"[yellow]:[/yellow] {ok} , {fail} ")

    wait = max(delay * 2, 5)
    console.print(f"[yellow] {wait:.0f}s ...[/yellow]")
    time.sleep(wait)


def run_verify(gateway_url, delay):
    console.print()
    console.rule(
        f"[bold]Phase 2:   {DISPLAY_NAME}  Session ({len(VERIFY_QUESTIONS)} )[/bold]"
    )

    verify_user = f"{USER_ID}-verify"
    console.print(f"[yellow]:[/yellow] {verify_user} ( session)")

    results = []
    total = len(VERIFY_QUESTIONS)

    for i, item in enumerate(VERIFY_QUESTIONS, 1):
        q, expected = item["question"], item["expected"]
        console.rule(f"[dim]{i}/{total}[/dim]", style="dim")
        console.print(
            Panel(
                f"{q}\n[dim]: {expected}[/dim]",
                title=f"[bold cyan] [{i}/{total}][/bold cyan]",
                border_style="cyan",
            )
        )

        try:
            data = send_message(gateway_url, q, verify_user)
            reply = extract_reply_text(data)
            render_reply(reply)
            results.append({"expected": expected, "success": True})
        except Exception as e:
            console.print(f"[red][ERROR][/red] {e}")
            results.append({"expected": expected, "success": False})

        if i < total:
            time.sleep(delay)

    console.print()
    console.rule(f"[bold]  {DISPLAY_NAME}[/bold]")

    table = Table(title=f"  {DISPLAY_NAME} ({USER_ID})")
    table.add_column("#", style="bold", width=4)
    table.add_column("", width=6)
    table.add_column("", style="dim")

    for i, r in enumerate(results, 1):
        status = "[green]OK[/green]" if r.get("success") else "[red]FAIL[/red]"
        table.add_row(str(i), status, r["expected"])

    console.print(table)

    ok = sum(1 for r in results if r.get("success"))
    console.print(f"\n[yellow]: {ok}/{total}[/yellow]")
    console.print(
        "[yellow]:  session  before_prompt_build [/yellow]"
    )




def main():
    parser = argparse.ArgumentParser(description=f"Memory   {DISPLAY_NAME}")
    parser.add_argument(
        "--gateway",
        default=DEFAULT_GATEWAY,
        help=f"OpenClaw Gateway  (: {DEFAULT_GATEWAY})",
    )
    parser.add_argument(
        "--phase",
        choices=["all", "chat", "verify"],
        default="all",
        help="all=, chat=, verify= (: all)",
    )
    parser.add_argument("--delay", type=float, default=3.0, help=" (: 3)")
    args = parser.parse_args()

    gateway_url = args.gateway.rstrip("/")
    console.print(f"[bold]OpenClaw Plugin   {DISPLAY_NAME}[/bold]")
    console.print(f"[yellow]Gateway:[/yellow] {gateway_url}")

    if args.phase in ("all", "chat"):
        run_chat(gateway_url, args.delay)
    if args.phase in ("all", "verify"):
        run_verify(gateway_url, args.delay)

    console.print("\n[yellow][/yellow]")


if __name__ == "__main__":
    main()
