# Copyright (c) 2026 Beijing Volcano Engine Technology Co., Ltd.
# SPDX-License-Identifier: Apache-2.0

import asyncio
import re
import tempfile
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from openviking.prompts import render_prompt
from openviking.session.memory.utils.language import (
    _detect_language_from_text,
    resolve_output_language,
    resolve_output_language_from_conversation,
)


class TestLanguageDetection:
    """"""

    def test_detect_language_chinese(self):
        text = ""
        language = _detect_language_from_text(text, fallback_language="en")
        assert language == "zh-CN"

    def test_detect_language_english_fallback(self):
        text = "This is an English document for testing language detection"
        language = _detect_language_from_text(text, fallback_language="en")
        assert language == "en"

    def test_detect_language_japanese(self):
        text = ""
        language = _detect_language_from_text(text, fallback_language="en")
        assert language == "ja"

    def test_detect_language_korean(self):
        text = "  "
        language = _detect_language_from_text(text, fallback_language="en")
        assert language == "ko"

    def test_detect_language_russian(self):
        text = "  "
        language = _detect_language_from_text(text, fallback_language="en")
        assert language == "ru"

    def test_detect_language_arabic(self):
        text = "   "
        language = _detect_language_from_text(text, fallback_language="en")
        assert language == "ar"

    def test_detect_language_empty_text(self):
        text = ""
        language = _detect_language_from_text(text, fallback_language="en")
        assert language == "en"

    def test_detect_language_mixed_chinese_english(self):
        text = " mixed "
        language = _detect_language_from_text(text, fallback_language="en")
        assert language == "zh-CN"


class TestLanguageFlow:
    """ + """

    @pytest.mark.parametrize(
        "lang,content,file_name",
        [
            ("zh-CN", "Python", "chinese_code.py"),
            ("en", "This is an English Python file for testing", "english_code.py"),
            ("ja", "Python", "japanese_code.py"),
            ("ko", "  Python   ", "korean_code.py"),
            ("ru", "    Python ", "russian_code.py"),
            ("ar", "     ", "arabic_code.py"),
        ],
    )
    def test_language_detection_to_template_flow(self, lang, content, file_name):
        """ -> output_language  -> prompt """
        detected_lang = _detect_language_from_text(content, fallback_language="en")
        assert detected_lang == lang, f"Expected {lang}, got {detected_lang}"

        prompt = render_prompt(
            "semantic.code_summary",
            {"file_name": file_name, "content": content, "output_language": detected_lang},
        )
        assert f"Output Language: {lang}" in prompt


class TestOverviewGenerationFlow:
    """"""

    @pytest.mark.parametrize(
        "lang,file_summaries",
        [
            ("zh-CN", "[1] file1.py: Python\n[2] file2.py: "),
            ("en", "[1] file1.py: This is a Python file\n[2] file2.py: Another file"),
            ("ja", "[1] file1.py: Python\n[2] file2.py: Python"),
        ],
    )
    def test_overview_generation_language_flow(self, lang, file_summaries):
        """ ->  -> overview """
        detected_lang = _detect_language_from_text(file_summaries, fallback_language="en")
        assert detected_lang == lang

        prompt = render_prompt(
            "semantic.overview_generation",
            {
                "dir_name": "test_dir",
                "file_summaries": file_summaries,
                "children_abstracts": "",
                "output_language": detected_lang,
            },
        )
        assert f"Output Language: {lang}" in prompt

    def test_overview_generation_prompt_preserves_repository_hierarchy(self):
        prompt = render_prompt(
            "semantic.overview_generation",
            {
                "dir_name": "repo-root",
                "file_summaries": "[1] pyproject.toml: Python project config",
                "children_abstracts": "- backend/: API service\n- frontend/: web UI",
                "output_language": "en",
            },
        )

        assert "Relationship rules:" in prompt
        assert (
            "- Treat child directories as parts of the same repository unless the summaries clearly show they are independent projects."
            in prompt
        )
        assert (
            "- Do not describe every child directory as an independent project by default."
            in prompt
        )
        assert (
            "- When the summaries suggest a code repository, explain how subdirectories relate to the whole repo, such as services, libraries, apps, modules, or support folders."
            in prompt
        )


class LanguageAwareMockVLM:
    """ MockVLM prompt  Output Language """

    def __init__(self):
        self.is_available = MagicMock(return_value=True)
        self.prompts_received = []
        self.language_responses = {
            "zh-CN": "",
            "en": "English summary: This is a test function",
            "ja": "",
            "ko": " :   ",
            "ru": "  :   ",
            "ar": " :   ",
        }

    async def get_completion_async(self, prompt: str) -> str:
        self.prompts_received.append(prompt)
        for lang, response in self.language_responses.items():
            if f"Output Language: {lang}" in prompt:
                return response
        return self.language_responses["en"]


def _verify_content_language(text: str, expected_lang: str) -> bool:
    """"""
    chinese_chars = sum(1 for c in text if "\u4e00" <= c <= "\u9fff")
    japanese_chars = sum(1 for c in text if "\u3040" <= c <= "\u309f" or "\u30a0" <= c <= "\u30ff")
    korean_chars = sum(1 for c in text if "\uac00" <= c <= "\ud7af")
    russian_chars = sum(1 for c in text if "\u0400" <= c <= "\u04ff")
    arabic_chars = sum(1 for c in text if "\u0600" <= c <= "\u06ff")

    thresholds = {
        "zh-CN": chinese_chars >= 2,
        "en": re.search(r"\b(the|is|are|test|function)\b", text, re.I) is not None,
        "ja": japanese_chars >= 2,
        "ko": korean_chars >= 2,
        "ru": russian_chars >= 2,
        "ar": arabic_chars >= 2,
    }
    return thresholds.get(expected_lang, False)


class TestGenerateTextSummaryOutputLanguage:
    """ _generate_text_summary """

    @pytest.fixture
    def temp_multilang_files(self):
        """"""
        with tempfile.TemporaryDirectory() as tmpdir:
            tmppath = Path(tmpdir)
            files = {}

            files["chinese_py"] = tmppath / "chinese_code.py"
            files["chinese_py"].write_text("

            files["english_py"] = tmppath / "english_code.py"
            files["english_py"].write_text(
                "# English Python file\ndef hello():\n    print('Hello World')\n"
            )

            files["japanese_py"] = tmppath / "japanese_code.py"
            files["japanese_py"].write_text(
                "
            )

            files["korean_py"] = tmppath / "korean_code.py"
            files["korean_py"].write_text(
                "
            )

            files["chinese_md"] = tmppath / "chinese_doc.md"
            files["chinese_md"].write_text("

            files["english_md"] = tmppath / "english_doc.md"
            files["english_md"].write_text(
                "# English Documentation\n\nThis is a test document with English content.\n"
            )

            yield files

    def _create_mock_viking_fs(self, content: str) -> MagicMock:
        mock_fs = MagicMock()
        mock_fs.read_file = AsyncMock(return_value=content)
        return mock_fs

    def _create_mock_config(self, mock_vlm: LanguageAwareMockVLM) -> MagicMock:
        mock_config = MagicMock()
        mock_config.vlm = mock_vlm
        mock_config.language_fallback = "en"
        mock_config.semantic.max_file_content_chars = 10000
        mock_config.code.code_summary_mode = "llm"
        return mock_config

    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        "file_key,file_name,expected_lang",
        [
            ("chinese_py", "chinese_code.py", "zh-CN"),
            ("english_py", "english_code.py", "en"),
            ("japanese_py", "japanese_code.py", "ja"),
            ("korean_py", "korean_code.py", "ko"),
            ("chinese_md", "chinese_doc.md", "zh-CN"),
            ("english_md", "english_doc.md", "en"),
        ],
    )
    async def test_e2e_code_output_language(
        self, temp_multilang_files, file_key, file_name, expected_lang
    ):
        """ ->  -> """
        from openviking.storage.queuefs.semantic_processor import SemanticProcessor

        content = Path(temp_multilang_files[file_key]).read_text()
        mock_vlm = LanguageAwareMockVLM()
        mock_viking_fs = self._create_mock_viking_fs(content)
        mock_config = self._create_mock_config(mock_vlm)

        with patch(
            "openviking.storage.queuefs.semantic_processor.get_viking_fs",
            return_value=mock_viking_fs,
        ):
            with patch(
                "openviking.storage.queuefs.semantic_processor.get_openviking_config",
                return_value=mock_config,
            ):
                processor = SemanticProcessor()
                processor._current_ctx = MagicMock()

                result = await processor._generate_text_summary(
                    file_path=temp_multilang_files[file_key],
                    file_name=file_name,
                    llm_sem=asyncio.Semaphore(1),
                )

                prompt_sent = mock_vlm.prompts_received[0]
                assert f"Output Language: {expected_lang}" in prompt_sent, (
                    f"{file_name}: Prompt missing Output Language: {expected_lang}"
                )

                assert _verify_content_language(result["summary"], expected_lang), (
                    f"{file_name}: Content language mismatch. Expected {expected_lang}, got: {result['summary']}"
                )

    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        "content,file_name,expected_lang",
        [
            ("    Python", "russian_code.py", "ru"),
            ("     ", "arabic_code.py", "ar"),
        ],
    )
    async def test_e2e_russian_arabic_output_language(self, content, file_name, expected_lang):
        """"""
        from openviking.storage.queuefs.semantic_processor import SemanticProcessor

        mock_vlm = LanguageAwareMockVLM()
        mock_viking_fs = self._create_mock_viking_fs(content)
        mock_config = self._create_mock_config(mock_vlm)

        with patch(
            "openviking.storage.queuefs.semantic_processor.get_viking_fs",
            return_value=mock_viking_fs,
        ):
            with patch(
                "openviking.storage.queuefs.semantic_processor.get_openviking_config",
                return_value=mock_config,
            ):
                processor = SemanticProcessor()
                processor._current_ctx = MagicMock()

                result = await processor._generate_text_summary(
                    file_path=f"/tmp/{file_name}",
                    file_name=file_name,
                    llm_sem=asyncio.Semaphore(1),
                )

                prompt_sent = mock_vlm.prompts_received[0]
                assert f"Output Language: {expected_lang}" in prompt_sent

                assert _verify_content_language(result["summary"], expected_lang), (
                    f"{file_name}: Content language mismatch. Expected {expected_lang}, got: {result['summary']}"
                )


class TestOutputLanguageOverride:
    """Config-level `output_language_override` bypasses content-based detection."""

    def _make_config(self, override: str = "", fallback: str = "en"):
        config = MagicMock()
        config.output_language_override = override
        config.language_fallback = fallback
        return config

    def test_override_unset_detects_from_content(self):
        config = self._make_config(override="")
        result = resolve_output_language("", config=config)
        assert result == "ja"

    def test_override_unset_uses_fallback_for_latin_text(self):
        config = self._make_config(override="", fallback="en")
        result = resolve_output_language(
            "Plain English text with no special scripts", config=config
        )
        assert result == "en"

    def test_override_set_bypasses_detection(self):
        config = self._make_config(override="en")
        result = resolve_output_language("", config=config)
        assert result == "en"

    def test_override_set_wins_over_fallback(self):
        config = self._make_config(override="zh-CN", fallback="en")
        result = resolve_output_language("Plain English text", config=config)
        assert result == "zh-CN"

    def test_override_whitespace_treated_as_unset(self):
        config = self._make_config(override="   ")
        result = resolve_output_language("", config=config)
        assert result == "ja"

    def test_conversation_override_set_bypasses_detection(self):
        config = self._make_config(override="en")
        conversation = "[user]: \n[assistant]: reply"
        result = resolve_output_language_from_conversation(conversation, config=config)
        assert result == "en"

    def test_conversation_override_unset_detects_from_user_content(self):
        config = self._make_config(override="")
        conversation = "[user]: \n[assistant]: reply"
        result = resolve_output_language_from_conversation(conversation, config=config)
        assert result == "ja"
