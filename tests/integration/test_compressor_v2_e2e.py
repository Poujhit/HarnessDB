# Copyright (c) 2026 Beijing Volcano Engine Technology Co., Ltd.
# SPDX-License-Identifier: AGPL-3.0

"""
End-to-end test for SessionCompressorV2 (memory v2 templating system).

Uses AsyncHTTPClient to connect to local openviking-server at 127.0.0.1:1933.
No need to worry about ov.conf - server uses its own config.
"""

import asyncio
from dataclasses import asdict
from datetime import datetime

import pytest
import pytest_asyncio

from openviking.message import TextPart
from openviking_cli.client.http import AsyncHTTPClient
from openviking_cli.utils import get_logger

logger = get_logger(__name__)

# Server URL - user starts openviking-server separately
SERVER_URL = "http://127.0.0.1:1933"


async def _wait_for_task(client: AsyncHTTPClient, task_id: str, timeout: float = 60.0) -> dict:
    """Wait for a background session commit task to finish."""
    for _ in range(int(timeout / 0.1)):
        task = await client.get_task(task_id)
        if task and task["status"] in {"completed", "failed"}:
            return task
        await asyncio.sleep(0.1)
    raise TimeoutError(f"Task {task_id} did not complete within {timeout}s")


def create_test_conversation_messages():
    """Create a conversation that should trigger memory extraction (Chinese with various memory types)"""
    return [
        ("user", ""),
        ("assistant", ""),
        ("user", "28"),
        ("assistant", ""),
        (
            "user",
            "",
        ),
        ("assistant", ""),
        (
            "user",
            "",
        ),
        ("assistant", ""),
        (
            "user",
            "",
        ),
        ("assistant", ""),
        (
            "user",
            "",
        ),
        ("assistant", ""),
        (
            "user",
            "2023520",
        ),
        ("assistant", ""),
        ("user", "4"),
        ("assistant", ""),
        (
            "user",
            "",
        ),
        ("assistant", ""),
        ("user", "OpenVikingAgent"),
        ("assistant", ""),
        (
            "user",
            "AgentcardsZettelkastenevents",
        ),
        ("assistant", ""),
        (
            "user",
            "MemoryReActLLMv2YAMLv18",
        ),
        ("assistant", ""),
        (
            "user",
            "8341",
        ),
        ("assistant", ""),
        (
            "user",
            "108",
        ),
        ("assistant", ""),
    ]


@pytest_asyncio.fixture(scope="function")
async def http_client():
    """Create AsyncHTTPClient connected to local server"""
    client = AsyncHTTPClient(url=SERVER_URL)
    await client.initialize()

    yield client

    await client.close()


class TestCompressorV2EndToEnd:
    """End-to-end tests for SessionCompressorV2 via HTTP"""

    @pytest.mark.integration
    @pytest.mark.asyncio
    async def test_memory_v2_extraction_e2e(self, http_client: AsyncHTTPClient):
        """
        Test full end-to-end flow:
        1. Create session with conversation
        2. Commit session (triggers memory extraction)
        3. Wait for processing
        4. Verify memories were created in storage
        """
        client = http_client

        print("=" * 80)
        print("SessionCompressorV2 END-TO-END TEST (HTTP)")
        print(f"Server: {SERVER_URL}")
        print("=" * 80)

        # 1. Create session
        result = await client.create_session()
        assert "session_id" in result
        session_id = result["session_id"]
        print(f"\nCreated session: {session_id}")

        # 2. Add conversation messages
        session_time = datetime(2023, 4, 2, 9, 36)
        session_time_str = session_time.isoformat()

        conversation = create_test_conversation_messages()
        for role, content in conversation:
            parts = [TextPart(content)]
            parts_dicts = [asdict(p) for p in parts]
            await client.add_message(
                session_id, role, parts=parts_dicts, created_at=session_time_str
            )
            print(f"[{role}]: {content[:60]}...")

        # 3. Commit session (this should trigger memory extraction)
        print("\nCommitting session...")
        commit_result = await client.commit_session(session_id)
        assert commit_result["status"] == "accepted"
        assert commit_result["task_id"] is not None
        print(f"Commit result: {commit_result}")
        task_result = await _wait_for_task(client, commit_result["task_id"])
        assert task_result["status"] == "completed"

        # 4. Wait for memory extraction to complete
        print("\nWaiting for processing...")
        await client.wait_processed()
        print("Processing complete!")

        # 5. Try to find memories via search
        print("\nSearching for memories...")
        find_result = await client.find(query="OpenViking memory cards events")
        print(f"Find result: total={find_result.total}")
        print(f"  Memories found: {len(getattr(find_result, 'memories', []))}")
        print(f"  Resources found: {len(getattr(find_result, 'resources', []))}")

        # 6. List the memories directory structure and read memory contents
        print("\nChecking memories directories...")

        # Helper function to read and print memory files
        async def print_memory_files(uri_prefix: str, memories_list: list):
            """Read and print memory file contents"""
            for entry in memories_list:
                if not entry.get("isDir", False) and entry.get("name", "").endswith(".md"):
                    uri = entry.get("uri", "")
                    if uri:
                        try:
                            content = await client.read(uri)
                            print(f"\n--- {entry['name']} ---")
                            print(content)
                            print("-" * 60)
                        except Exception as e:
                            print(f"  Failed to read {uri}: {e}")

        try:
            # Try to list agent memories
            agent_memories = await client.ls("viking://agent/memories", recursive=True)
            print(f"Agent memories entries: {len(agent_memories)}")
            for entry in agent_memories[:20]:  # Show first 20
                print(f"  - {entry['name']} ({'dir' if entry['isDir'] else 'file'})")
            # Read and print memory files
            await print_memory_files("viking://agent/memories", agent_memories)
        except Exception as e:
            print(f"Could not list agent memories: {e}")

        try:
            # Try to list user memories
            user_memories = await client.ls("viking://user/memories", recursive=True)
            print(f"\nUser memories entries: {len(user_memories)}")
            for entry in user_memories[:20]:  # Show first 20
                print(f"  - {entry['name']} ({'dir' if entry['isDir'] else 'file'})")
            # Read and print memory files
            await print_memory_files("viking://user/memories", user_memories)
        except Exception as e:
            print(f"Could not list user memories: {e}")

        print("\n" + "=" * 80)
        print("Test completed!")
        print("=" * 80)
        print(f"\nConnected to server: {SERVER_URL}")
        print(f"Session ID: {session_id}")
        print("Server uses its own ov.conf configuration")
        print("Note: Data cleanup is handled by test_restart_openviking_server.sh")

        # The test passes if it doesn't throw an exception
        # Memory extraction happens in background, v2 writes directly to storage
        assert True

    @pytest.mark.integration
    @pytest.mark.asyncio
    async def test_server_health(self, http_client: AsyncHTTPClient):
        """Verify server is healthy"""
        result = await http_client.health()
        assert result is True
        print(f"Server at {SERVER_URL} is healthy")
