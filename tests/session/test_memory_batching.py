# Copyright (c) 2026 Beijing Volcano Engine Technology Co., Ltd.
# SPDX-License-Identifier: AGPL-3.0

import asyncio
import logging
import os
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from openviking.storage.queuefs.semantic_msg import SemanticMsg
from openviking.storage.queuefs.semantic_processor import SemanticProcessor

skip_if_not_manual = pytest.mark.skipif(
    os.environ.get("RUN_MANUAL") != "1", reason=" RUN_MANUAL=1 "
)

logger = logging.getLogger(__name__)

TRIP_DAYS = [
    {"day": 1, "route": " - ", "highlights": ""},
    {"day": 2, "route": " -  - ", "highlights": ""},
    {"day": 3, "route": " -  - ", "highlights": ""},
    {"day": 4, "route": " -  - ", "highlights": ""},
    {"day": 5, "route": " -  - ", "highlights": ""},
    {"day": 6, "route": " -  -  - ", "highlights": ""},
    {"day": 7, "route": " -  - ", "highlights": ""},
    {"day": 8, "route": " -  -  - ", "highlights": ""},
    {"day": 9, "route": " -  - ", "highlights": ""},
    {"day": 10, "route": " - ", "highlights": ""},
]


class NorthwestTripMockVLM:
    """ LLM """

    def __init__(self):
        self.is_available = MagicMock(return_value=True)
        self.call_count = 0
        self.max_concurrent = 20

    async def get_completion_async(self, prompt: str) -> str:
        self.call_count += 1
        if "summary" in prompt.lower() or "" in prompt:
            return f" {self.call_count % 10 + 1} "

        day_info = TRIP_DAYS[self.call_count % 10]
        content = f" {day_info['day']}  {day_info['route']} "
        content += f" {day_info['highlights']} "
        content += " "
        content += " "
        content += " "
        return (content * 10)[:2000]


@pytest.mark.asyncio
async def test_manual_memory_batching_100_files(monkeypatch):
    """
     100 

    1.  10  10  100 
    2.  1000 
    3. Batching 100 
    """
    file_count = 100
    mock_vlm = NorthwestTripMockVLM()

    mock_config = MagicMock()
    mock_config.vlm = mock_vlm
    mock_config.language_fallback = "zh-CN"
    mock_config.semantic.max_file_content_chars = 30000
    mock_config.semantic.max_skeleton_chars = 5000
    mock_config.semantic.max_overview_prompt_chars = 60000
    mock_config.semantic.overview_batch_size = 50
    mock_config.semantic.abstract_max_chars = 256
    mock_config.semantic.overview_max_chars = 4000
    mock_config.semantic.max_concurrent_llm = 10
    mock_config.code.code_summary_mode = "llm"

    class MockVikingFS:
        def __init__(self):
            self.files = []
            for i in range(file_count):
                day = (i // 10) + 1
                entry = (i % 10) + 1
                self.files.append(
                    {
                        "name": f"day_{day:02d}_entry_{entry:02d}.txt",
                        "isDir": False,
                        "uri": f"viking://user/memories/northwest_trip/day_{day:02d}_entry_{entry:02d}.txt",
                    }
                )

        async def ls(self, uri, ctx=None):
            return self.files

        async def read_file(self, uri, ctx=None):
            return await mock_vlm.get_completion_async(f"Generate diary for {uri}")

        async def write_file(self, uri, content, ctx=None):
            return True

        def _uri_to_path(self, uri, ctx=None):
            return uri.replace("viking://", "/")

    mock_fs = MockVikingFS()

    mock_wait_tracker = MagicMock()
    mock_embedding_tracker = MagicMock()
    mock_embedding_tracker.register = AsyncMock()

    with (
        patch(
            "openviking.storage.queuefs.semantic_processor.get_openviking_config",
            return_value=mock_config,
        ),
        patch("openviking.storage.queuefs.semantic_processor.get_viking_fs", return_value=mock_fs),
        patch(
            "openviking.storage.queuefs.semantic_processor.get_request_wait_tracker",
            return_value=mock_wait_tracker,
        ),
        patch(
            "openviking.storage.queuefs.embedding_tracker.EmbeddingTaskTracker.get_instance",
            return_value=mock_embedding_tracker,
        ),
    ):
        processor = SemanticProcessor(max_concurrent_llm=10)

        active_concurrency = 0
        max_observed_concurrency = 0
        generate_summary_calls = []
        _generate_single_file_summary = processor._generate_single_file_summary

        async def mock_generate_summary(*args, **kwargs):
            nonlocal active_concurrency, max_observed_concurrency, generate_summary_calls
            try:
                active_concurrency += 1
                max_observed_concurrency = max(max_observed_concurrency, active_concurrency)
                await asyncio.sleep(0.01)
                return await _generate_single_file_summary(*args, **kwargs)
            finally:
                active_concurrency -= 1

        monkeypatch.setattr(processor, "_generate_single_file_summary", mock_generate_summary)

        msg = SemanticMsg(
            uri="viking://user/memories/northwest_trip",
            context_type="memory",
            telemetry_id="tel-stress-northwest-100",
            changes={"added": [f["uri"] for f in mock_fs.files], "modified": [], "deleted": []},
        )

        print(f"\n[Manual Test]  {file_count} ...")
        await processor._process_memory_directory(msg)

    print(f"[Manual Test] LLM : {mock_vlm.call_count}")
    print(f"[Verification] : {max_observed_concurrency}")

    assert max_observed_concurrency <= 10, (
        f": {max_observed_concurrency}"
    )
    assert max_observed_concurrency > 0

    assert mock_vlm.call_count >= 102
    assert mock_embedding_tracker.register.called

    print("[Manual Test] ")


if __name__ == "__main__":
    os.environ["RUN_MANUAL"] = "1"
    import sys

    sys.exit(pytest.main([__file__]))
