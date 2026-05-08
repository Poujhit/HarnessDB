#!/usr/bin/env python3
"""
Alice  

        

 API Key:
    API Key  Admin API 

    1. ov.conf  server.root_api_key "test"
    2.  root_api_key :
         curl -X POST http://localhost:1933/api/v1/admin/accounts \
           -H "X-API-Key: test" -H "Content-Type: application/json" \
           -d '{"account_id": "demo-team", "admin_user_id": "alice"}'
        user_key  Alice  API Key
    3.  setup_users.py Key  user_keys.json

:
    uv run examples/cloud/alice.py
    uv run examples/cloud/alice.py --url http://localhost:1933 --api-key <alice_key>
"""

import argparse
import json
import sys
import time

import openviking as ov
from openviking_cli.utils.async_utils import run_async


def load_key_from_file(user="alice"):
    try:
        with open("examples/cloud/user_keys.json") as f:
            keys = json.load(f)
        return keys["url"], keys[f"{user}_key"]
    except (FileNotFoundError, KeyError):
        return None, None


def main():
    parser = argparse.ArgumentParser(description="Alice ")
    parser.add_argument("--url", default=None, help="Server URL")
    parser.add_argument("--api-key", default=None, help="Alice  API Key")
    args = parser.parse_args()

    url, api_key = args.url, args.api_key
    if not api_key:
        url_from_file, key_from_file = load_key_from_file("alice")
        url = url or url_from_file or "http://localhost:1933"
        api_key = key_from_file
    if not url:
        url = "http://localhost:1933"
    if not api_key:
        print("
        sys.exit(1)

    print(f"Server: {url}")
    print("User:   alice")
    print("Key:    [hidden]")

    client = ov.SyncHTTPClient(url=url, api_key=api_key, agent_id="alice-agent")
    client.initialize()

    try:
        print("\n== 1. : OpenViking README ==")
        result = client.add_resource(
            path="https://raw.githubusercontent.com/volcengine/OpenViking/refs/heads/main/README.md",
            reason="",
        )
        readme_uri = result.get("root_uri", "")
        print(f"  URI: {readme_uri}")
        print("  ...")
        client.wait_processed()
        print("  ")

        print("\n== 2.  ==")
        entries = client.ls("viking://")
        for entry in entries:
            if isinstance(entry, dict):
                kind = "dir " if entry.get("isDir") else "file"
                print(f"  [{kind}] {entry.get('name', '?')}")

        if readme_uri:
            print("\n== 3.  ==")
            abstract = client.abstract(readme_uri)
            print(f"  {abstract[:300]}")

        print("\n== 4. : 'context database for AI agent' ==")
        results = client.find("context database for AI agent", limit=3)
        if hasattr(results, "resources") and results.resources:
            for i, r in enumerate(results.resources, 1):
                print(f"  {i}. [{r.score:.3f}] {r.uri}")

        print("\n== 5. :  ==")
        session = client.session()
        print(f"  Session: {session.session_id}")

        messages = [
            ("user", " OpenViking  Context Database"),
            (
                "assistant",
                " OpenViking 1)  "
                "2) L0/L1/L2 token 3)  RAG  "
                "4)  session  memory ",
            ),
            ("user", " VikingDB "),
            (
                "assistant",
                " VikingDB 1)  "
                "2) VikingDB  "
                "3) ",
            ),
            ("user", " TOS prefix  ov"),
            (
                "assistant",
                "AGFS  S3  TOS"
                "bucket  openvikingdataprefix  ov ov/ "
                "AK/SK  IAM  bucket",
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
        client.wait_processed()
        print("  ")

        print("\n== 7.  ==")
        try:
            mem_entries = client.ls("viking://user/alice/memories")
            for entry in mem_entries:
                if isinstance(entry, dict):
                    kind = "dir " if entry.get("isDir") else "file"
                    print(f"  [{kind}] {entry.get('name', '?')}")
        except Exception:
            print("  ")

        print("\n== 8. : ' VikingDB' ==")
        results = client.find(" VikingDB ", limit=3)
        if hasattr(results, "memories") and results.memories:
            print("  :")
            for i, m in enumerate(results.memories, 1):
                desc = m.abstract or m.overview or str(m.uri)
                print(f"  {i}. [{m.score:.3f}] {desc[:150]}")
        if hasattr(results, "resources") and results.resources:
            print("  :")
            for i, r in enumerate(results.resources, 1):
                print(f"  {i}. [{r.score:.3f}] {r.uri}")

        print("\nAlice ")

    finally:
        client.close()


if __name__ == "__main__":
    main()
