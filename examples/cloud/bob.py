#!/usr/bin/env python3
"""
Bob  

          

 API Key:
    API Key 

    1.  Alice Key  Bob:
         curl -X POST http://localhost:1933/api/v1/admin/accounts/demo-team/users \
           -H "X-API-Key: <alice_key>" -H "Content-Type: application/json" \
           -d '{"user_id": "bob", "role": "user"}'
        user_key  Bob  API Key
    2.  setup_users.py Key  user_keys.json

 alice.py  Alice :
    uv run examples/cloud/bob.py
    uv run examples/cloud/bob.py --url http://localhost:1933 --api-key <bob_key>
"""

import argparse
import json
import sys
import time

import openviking as ov
from openviking_cli.utils.async_utils import run_async


def load_key_from_file(user="bob"):
    try:
        with open("examples/cloud/user_keys.json") as f:
            keys = json.load(f)
        return keys["url"], keys[f"{user}_key"]
    except (FileNotFoundError, KeyError):
        return None, None


def main():
    parser = argparse.ArgumentParser(description="Bob ")
    parser.add_argument("--url", default=None, help="Server URL")
    parser.add_argument("--api-key", default=None, help="Bob  API Key")
    args = parser.parse_args()

    url, api_key = args.url, args.api_key
    if not api_key:
        url_from_file, key_from_file = load_key_from_file("bob")
        url = url or url_from_file or "http://localhost:1933"
        api_key = key_from_file
    if not url:
        url = "http://localhost:1933"
    if not api_key:
        print("
        sys.exit(1)

    print(f"Server: {url}")
    print("User:   bob")
    print("Key:    [hidden]")

    client = ov.SyncHTTPClient(url=url, api_key=api_key, agent_id="bob-agent")
    client.initialize()

    try:
        print("\n== 1.  ==")
        entries = client.ls("viking://")
        if not entries:
            print("  Alice ")
        for entry in entries:
            if isinstance(entry, dict):
                kind = "dir " if entry.get("isDir") else "file"
                print(f"  [{kind}] {entry.get('name', '?')}")

        print("\n== 2. : '' ==")
        results = client.find("", limit=5)
        if hasattr(results, "memories") and results.memories:
            print("  :")
            for i, m in enumerate(results.memories, 1):
                desc = m.abstract or m.overview or str(m.uri)
                print(f"  {i}. [{m.score:.3f}] {desc[:150]}")
        else:
            print("  Alice  commit")
        if hasattr(results, "resources") and results.resources:
            print("  :")
            for i, r in enumerate(results.resources, 1):
                print(f"  {i}. [{r.score:.3f}] {r.uri}")

        print("\n== 3. : ' TOS ' ==")
        results = client.find(" TOS bucket ", limit=3)
        if hasattr(results, "memories") and results.memories:
            for i, m in enumerate(results.memories, 1):
                desc = m.abstract or m.overview or str(m.uri)
                print(f"  {i}. [{m.score:.3f}] {desc[:150]}")
        else:
            print("  ")

        print("\n== 4. : CONTRIBUTING.md ==")
        result = client.add_resource(
            path="https://raw.githubusercontent.com/volcengine/OpenViking/refs/heads/main/CONTRIBUTING.md",
            reason="",
        )
        bob_uri = result.get("root_uri", "")
        print(f"  URI: {bob_uri}")
        print("  ...")
        client.wait_processed(timeout=120)
        print("  ")

        print("\n== 5. :  ==")
        session = client.session()
        print(f"  Session: {session.session_id}")

        messages = [
            ("user", " OpenViking "),
            (
                "assistant",
                "1) Fork  2)  feature branch "
                "3)  PR  CI 4) Code Review "
                " CONTRIBUTING.md",
            ),
            ("user", ""),
            (
                "assistant",
                "1)  Python 3.10+  uv "
                "2) git clone  uv sync  "
                "3)  examples/ov.conf.example  ~/.openviking/ov.conf  API Key "
                "4)  openviking-server  abi3 C++  cmake",
            ),
            ("user", ""),
            (
                "assistant",
                "1) uv run pytest  "
                "2) uv run pytest tests/unit -x  "
                "3) CI  lint + testPR ",
            ),
        ]
        for role, content in messages:
            run_async(session.add_message(role=role, content=content))
        print(f"   {len(messages)} ")

        print("\n== 6. : commit session ==")
        print("  ...")
        client.commit_session(session.session_id)
        print("  commit ")
        time.sleep(2)
        client.wait_processed(timeout=120)
        print("  ")

        print("\n== 7. : '' ==")
        results = client.find("", limit=3)
        if hasattr(results, "memories") and results.memories:
            print("  :")
            for i, m in enumerate(results.memories, 1):
                desc = m.abstract or m.overview or str(m.uri)
                print(f"  {i}. [{m.score:.3f}] {desc[:150]}")
        if hasattr(results, "resources") and results.resources:
            print("  :")
            for i, r in enumerate(results.resources, 1):
                print(f"  {i}. [{r.score:.3f}] {r.uri}")

        print("\n== 8. : '' ==")
        results = client.search(
            "",
            session_id=session.session_id,
            limit=3,
        )
        if hasattr(results, "resources") and results.resources:
            for i, r in enumerate(results.resources, 1):
                print(f"  {i}. [{r.score:.3f}] {r.uri}")
        if hasattr(results, "memories") and results.memories:
            for i, m in enumerate(results.memories, 1):
                desc = m.abstract or m.overview or str(m.uri)
                print(f"  {i}. [{m.score:.3f}] {desc[:100]}")

        print("\nBob ")

    finally:
        client.close()


if __name__ == "__main__":
    main()
