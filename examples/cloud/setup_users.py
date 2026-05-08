#!/usr/bin/env python3
"""
 API Key

:
    1.  GUIDE.md 
    2.  OpenViking Server:
         export OPENVIKING_CONFIG_FILE=examples/cloud/ov.conf
         openviking-server

 API Key :
    1.  ov.conf  server.root_api_key
    2.  root_api_key  POST /api/v1/admin/accounts  API Key
    3.  API Key  POST /api/v1/admin/accounts/{id}/users  API Key
    4.  API Key 

 "demo-team" alice  bob 

:
    uv run setup_users.py
    uv run setup_users.py --url http://localhost:1933 --root-key test
"""

import argparse
import json
import sys

import httpx


def main():
    parser = argparse.ArgumentParser(description="")
    parser.add_argument("--url", default="http://localhost:1933", help="Server URL")
    parser.add_argument("--root-key", default="test", help="ov.conf  root_api_key")
    args = parser.parse_args()

    base = args.url.rstrip("/")
    headers = {"X-API-Key": args.root_key, "Content-Type": "application/json"}

    resp = httpx.get(f"{base}/health")
    if not resp.is_success:
        print(f"Server : {resp.status_code}")
        sys.exit(1)
    print(f"Server : {resp.json()}")

    print("\n==  demo-team ==")
    resp = httpx.post(
        f"{base}/api/v1/admin/accounts",
        headers=headers,
        json={"account_id": "demo-team", "admin_user_id": "alice"},
    )
    if not resp.is_success:
        print(f": {resp.status_code} {resp.text}")
        sys.exit(1)
    result = resp.json()["result"]
    alice_key = result["user_key"]
    print("  : demo-team")
    print("  : alice (admin)")
    print(f"  Alice API Key: {alice_key}")

    print("\n==  bob ==")
    alice_headers = {"X-API-Key": alice_key, "Content-Type": "application/json"}
    resp = httpx.post(
        f"{base}/api/v1/admin/accounts/demo-team/users",
        headers=alice_headers,
        json={"user_id": "bob", "role": "user"},
    )
    if not resp.is_success:
        print(f": {resp.status_code} {resp.text}")
        sys.exit(1)
    result = resp.json()["result"]
    bob_key = result["user_key"]
    print("  : bob (user)")
    print(f"  Bob API Key: {bob_key}")

    keys = {
        "url": args.url,
        "account_id": "demo-team",
        "alice_key": alice_key,
        "bob_key": bob_key,
    }
    print("\n==  ==")
    print(json.dumps(keys, indent=2))

    keys_file = "examples/cloud/user_keys.json"
    with open(keys_file, "w") as f:
        json.dump(keys, f, indent=2)
    print(f"\n {keys_file}")


if __name__ == "__main__":
    main()
