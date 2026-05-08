"""
Context Engine 
 OpenClaw-OpenViking 
1. assemble() - archive 
2. compact() - 
3.  session recall -  session 
4. memory_recall  -  memory_recall 
5. ov_archive_expand  -  archive 
6. session  -  session 


- 
- API OV session archive 
-  .md 


- ECS  commitTokenThreshold  500 archive 
- OpenViking 
"""

import os
import time
from pathlib import Path
from typing import Dict, Optional, Set

import requests

from tests.base_cli_test import BaseOpenClawCLITest

SERVER_URL = os.environ.get("SERVER_URL", "http://127.0.0.1:1933")
OPENVIKING_API_KEY = os.environ.get("OPENVIKING_API_KEY", "test-root-api-key")
OPENVIKING_ACCOUNT = os.environ.get("OPENVIKING_ACCOUNT", "default")
OPENVIKING_USER = os.environ.get("OPENVIKING_USER", "default")
TASK_POLL_INTERVAL = 5
TASK_POLL_MAX_WAIT = 120


def _get_api_headers() -> Dict[str, str]:
    headers = {
        "X-API-Key": OPENVIKING_API_KEY,
        "Content-Type": "application/json",
    }
    if OPENVIKING_ACCOUNT and "." not in OPENVIKING_API_KEY:
        headers["X-OpenViking-Account"] = OPENVIKING_ACCOUNT
    if OPENVIKING_USER and "." not in OPENVIKING_API_KEY:
        headers["X-OpenViking-User"] = OPENVIKING_USER
    return headers


class OVSessionVerifier:
    """OV session  archive """

    def __init__(self, server_url: str = SERVER_URL, api_key: str = OPENVIKING_API_KEY):
        self.server_url = server_url
        self.headers = _get_api_headers()

    def list_session_ids(self) -> Set[str]:
        try:
            resp = requests.get(
                f"{self.server_url}/api/v1/sessions", headers=self.headers, timeout=10
            )
            if resp.status_code != 200:
                return set()
            sessions = resp.json().get("result", [])
            return {s["session_id"] for s in sessions}
        except Exception:
            return set()

    def find_new_session_id(self, before_ids: Set[str]) -> Optional[str]:
        after_ids = self.list_session_ids()
        new_ids = after_ids - before_ids
        return new_ids.pop() if new_ids else None

    def get_session_detail(self, session_id: str) -> Optional[Dict]:
        try:
            resp = requests.get(
                f"{self.server_url}/api/v1/sessions/{session_id}",
                headers=self.headers,
                timeout=10,
            )
            if resp.status_code == 200:
                return resp.json().get("result", {})
        except Exception:
            pass
        return None

    def commit_session(self, session_id: str) -> Optional[str]:
        try:
            resp = requests.post(
                f"{self.server_url}/api/v1/sessions/{session_id}/commit",
                headers=self.headers,
                timeout=30,
            )
            if resp.status_code == 200:
                return resp.json().get("result", {}).get("task_id")
        except Exception:
            pass
        return None

    def poll_task_until_done(
        self, task_id: str, max_wait: int = TASK_POLL_MAX_WAIT
    ) -> Optional[Dict]:
        start = time.time()
        while time.time() - start < max_wait:
            try:
                resp = requests.get(
                    f"{self.server_url}/api/v1/tasks/{task_id}",
                    headers=self.headers,
                    timeout=10,
                )
                if resp.status_code == 200:
                    task_data = resp.json().get("result", {})
                    status = task_data.get("status", "unknown")
                    if status in ("completed", "failed"):
                        return task_data
            except Exception:
                pass
            time.sleep(TASK_POLL_INTERVAL)
        return None

    def assert_archive_exists(self, session_id: str) -> bool:
        detail = self.get_session_detail(session_id)
        if not detail:
            return False
        return detail.get("archive_count", 0) > 0 or detail.get("latest_archive_id") is not None

    def assert_memories_extracted(self, session_id: str) -> bool:
        task_id = self.commit_session(session_id)
        if not task_id:
            return False
        result = self.poll_task_until_done(task_id)
        if not result or result.get("status") != "completed":
            return False
        extracted = result.get("result", {}).get("memories_extracted", {})
        if not extracted:
            return False
        total = sum(len(v) if isinstance(v, list) else v for v in extracted.values())
        return total > 0

    @staticmethod
    def snapshot_memory_files() -> Dict[str, float]:
        """ mtime   mtime"""
        files: Dict[str, float] = {}
        data_base = Path.home() / ".openviking" / "data" / "viking" / "default"
        for search_dir in [data_base / "user" / "default" / "memories", data_base / "agent"]:
            if not search_dir.exists():
                continue
            for md_file in search_dir.rglob("*.md"):
                try:
                    files[str(md_file)] = md_file.stat().st_mtime
                except Exception:
                    continue
        return files

    @staticmethod
    def find_new_or_updated_files(before: Dict[str, float], keyword: str = None) -> list:
        """ mtime """
        after = OVSessionVerifier.snapshot_memory_files()
        results = []
        for path_str, new_mtime in after.items():
            is_new = path_str not in before
            is_updated = not is_new and new_mtime > before[path_str]
            if not (is_new or is_updated):
                continue
            if keyword:
                try:
                    content = Path(path_str).read_text(encoding="utf-8")
                    if keyword not in content:
                        continue
                    results.append(
                        {
                            "path": path_str,
                            "status": "new" if is_new else "updated",
                            "content_preview": content[:200],
                        }
                    )
                except Exception:
                    continue
            else:
                results.append(
                    {
                        "path": path_str,
                        "status": "new" if is_new else "updated",
                    }
                )
        return results


class TestAssembleArchiveReplay(BaseOpenClawCLITest):
    """
    assemble() 
     archive  session  assemble 
      commit  archive   session   archive summary 
    """

    def test_assemble_replays_archive_summary(self):
        """archive  session  assemble """
        session_a = self.generate_unique_session_id(prefix="assemble_src")
        session_b = self.generate_unique_session_id(prefix="assemble_new")
        verifier = OVSessionVerifier()

        self.logger.info("[1/7]  OV session  +  mtime ")
        before_sessions = verifier.list_session_ids()
        before_files = OVSessionVerifier.snapshot_memory_files()

        self.logger.info("[2/7]  session A ")
        unique_marker = ""
        unique_detail = "2030"
        self.send_and_log(
            f"{unique_marker}{unique_detail}",
            session_id=session_a,
        )

        self.smart_wait_for_sync(
            check_message=f"{unique_marker}",
            keywords=[unique_detail],
            timeout=30.0,
            session_id=session_a,
        )

        self.logger.info("[3/7]  commit/archive ")
        for i in range(3):
            self.send_and_log(
                f"{unique_marker}{i + 1}{i + 1}",
                session_id=session_a,
            )
            time.sleep(3)

        self.logger.info("[4/7]  commit  archive ")
        ov_session_id = verifier.find_new_session_id(before_sessions)
        archive_exists = False
        if ov_session_id:
            task_id = verifier.commit_session(ov_session_id)
            if task_id:
                verifier.poll_task_until_done(task_id)
            time.sleep(5)
            archive_exists = verifier.assert_archive_exists(ov_session_id)
            self.logger.info(f"  Archive : {archive_exists}")
            if not archive_exists:
                self.logger.warning("  Archive  commit")
                task_id = verifier.commit_session(ov_session_id)
                if task_id:
                    verifier.poll_task_until_done(task_id)
                time.sleep(5)
                archive_exists = verifier.assert_archive_exists(ov_session_id)
                self.logger.info(f"   commit  Archive : {archive_exists}")
        else:
            time.sleep(5)

        self.logger.info("[5/7] ")
        memory_found = OVSessionVerifier.find_new_or_updated_files(before_files, keyword="")
        self.logger.info(f"  /'': {len(memory_found)}")
        for mf in memory_found:
            self.logger.info(f"  [{mf['status']}] {mf['path']}")
            if "content_preview" in mf:
                self.logger.info(f"  : {mf['content_preview'][:100]}")
        if not memory_found:
            self.logger.warning("  /''")

        self.logger.info("[6/7]  session B assemble  archive ")
        time.sleep(5)

        self.logger.info("[7/7]  session B  archive ")
        response = self.send_and_retry_on_timeout(
            f"{unique_marker}",
            session_id=session_b,
            timeout=300,
        )
        self.assertAnyKeywordInResponse(
            response,
            [[unique_marker]],
            case_sensitive=False,
        )


class TestMemoryRecallExplicit(BaseOpenClawCLITest):
    """
    memory_recall 
     memory_recall  auto-recall
      commit +    session   
    """

    def test_memory_recall_explicit_search(self):
        """ memory_recall """
        unique_marker = ""
        unique_detail = ""

        session_a = self.generate_unique_session_id(prefix="recall_explicit_source")
        session_b = self.generate_unique_session_id(prefix="recall_explicit_target")
        verifier = OVSessionVerifier()

        self.logger.info("[1/7]  OV session  +  mtime ")
        before_sessions = verifier.list_session_ids()
        before_files = OVSessionVerifier.snapshot_memory_files()

        self.logger.info("[2/7]  session A ")
        self.send_and_retry_on_timeout(
            f"{unique_marker}{unique_detail}100Gbps",
            session_id=session_a,
        )

        self.smart_wait_for_sync(
            check_message=f"{unique_marker}",
            keywords=["", ""],
            timeout=30.0,
            session_id=session_a,
        )

        self.logger.info("[3/7]  commit ")
        ov_session_id = verifier.find_new_session_id(before_sessions)
        commit_success = False
        if ov_session_id:
            task_id = verifier.commit_session(ov_session_id)
            if task_id:
                result = verifier.poll_task_until_done(task_id)
                if result:
                    status = result.get("status")
                    extracted = result.get("result", {}).get("memories_extracted", {})
                    self.logger.info(f"  Commit : {status}, : {extracted}")
                    commit_success = status == "completed"
        if not commit_success:
            self.logger.warning("  Commit ...")
        self.logger.info("  ...")
        time.sleep(10)

        self.logger.info("[4/7] ")
        memory_found = OVSessionVerifier.find_new_or_updated_files(
            before_files, keyword=unique_marker
        )
        self.logger.info(f"  /'{unique_marker}': {len(memory_found)}")
        for mf in memory_found:
            self.logger.info(f"  [{mf['status']}] {mf['path']}")
            if "content_preview" in mf:
                self.logger.info(f"  : {mf['content_preview'][:100]}")
        if not memory_found:
            self.logger.warning(f"  /'{unique_marker}'")

        self.logger.info("[5/7]  session B  memory_recall ")
        response = self.send_and_retry_on_timeout(
            "",
            session_id=session_b,
            timeout=300,
        )

        self.logger.info("[6/7] ")
        self.assertAnyKeywordInResponse(
            response,
            [[unique_marker, ""], [unique_detail, "", ""]],
            case_sensitive=False,
        )

        self.logger.info("[7/7] ")
        self.assertAnyKeywordInResponse(
            response,
            [["100Gbps", "100G", "Gbps", "", ""]],
            case_sensitive=False,
        )


class TestArchiveExpand(BaseOpenClawCLITest):
    """
    ov_archive_expand 
     archive  ov_archive_expand 
      commit  archive    
    """

    def test_archive_expand_restores_details(self):
        """archive """
        session_id = self.generate_unique_session_id(prefix="expand_test")
        verifier = OVSessionVerifier()

        self.logger.info("[1/8]  OV session  +  mtime ")
        before_sessions = verifier.list_session_ids()
        before_files = OVSessionVerifier.snapshot_memory_files()

        self.logger.info("[2/8] ")
        unique_marker = ""
        detail_1 = "480"
        detail_2 = "2027Q3"
        detail_3 = ""
        self.send_and_log(
            f"{unique_marker}{detail_1}{detail_2}{detail_3}12",
            session_id=session_id,
        )

        self.smart_wait_for_sync(
            check_message=f"{unique_marker}",
            keywords=["480"],
            timeout=30.0,
            session_id=session_id,
        )

        self.logger.info("[3/8]  archive ")
        for i in range(3):
            self.send_and_log(
                f"{unique_marker}{i + 1}",
                session_id=session_id,
            )
            time.sleep(3)

        self.logger.info("[4/8]  commit  archive ")
        ov_session_id = verifier.find_new_session_id(before_sessions)
        if ov_session_id:
            task_id = verifier.commit_session(ov_session_id)
            if task_id:
                verifier.poll_task_until_done(task_id)
        time.sleep(5)

        self.logger.info("[5/8]  archive API ")
        if ov_session_id:
            has_archive = verifier.assert_archive_exists(ov_session_id)
            self.logger.info(f"  Archive : {has_archive}")
            if not has_archive:
                self.logger.warning("  Archive expand ")

        self.logger.info("[6/8] ")
        memory_found = OVSessionVerifier.find_new_or_updated_files(
            before_files, keyword=unique_marker
        )
        self.logger.info(f"  /'{unique_marker}': {len(memory_found)}")
        for mf in memory_found:
            self.logger.info(f"  [{mf['status']}] {mf['path']}")
            if "content_preview" in mf:
                self.logger.info(f"  : {mf['content_preview'][:100]}")
        if not memory_found:
            self.logger.warning(f"  /'{unique_marker}'")

        self.logger.info("[7/8]  archive  ov_archive_expand")
        response = self.send_and_retry_on_timeout(
            f"{unique_marker}",
            session_id=session_id,
        )

        self.logger.info("[8/8]  archive ")
        self.assertAnyKeywordInResponse(
            response,
            [["480", "480"], ["2027", "Q3"], ["", ""]],
            case_sensitive=False,
        )


class TestSessionIsolation(BaseOpenClawCLITest):
    """
    session 
     session 
    OpenClaw (USER.md/MEMORY.md)
    session  session 
    session A   session B     
    """

    def test_session_isolation_no_cross_contamination(self):
        """ session """
        marker_a = ""
        detail_a = "AI"
        marker_b = ""
        detail_b = ""

        session_a = self.generate_unique_session_id(prefix="isolation_a")
        session_b = self.generate_unique_session_id(prefix="isolation_b")
        verifier = OVSessionVerifier()

        self.logger.info("[1/7]  OV session  +  mtime ")
        before_sessions = verifier.list_session_ids()
        before_files = OVSessionVerifier.snapshot_memory_files()

        self.logger.info("[2/7]  session A ")
        self.send_and_retry_on_timeout(
            f"{marker_a}{detail_a}GPU",
            session_id=session_a,
        )

        self.smart_wait_for_sync(
            check_message="",
            keywords=[marker_a],
            timeout=30.0,
            session_id=session_a,
        )

        self.logger.info("[3/7]  session B ")
        self.send_and_retry_on_timeout(
            f"{marker_b}{detail_b}",
            session_id=session_b,
        )

        self.smart_wait_for_sync(
            check_message="",
            keywords=[marker_b],
            timeout=30.0,
            session_id=session_b,
        )

        self.logger.info("[4/7]  commit  session")
        after_sessions = verifier.list_session_ids()
        new_sessions = after_sessions - before_sessions
        for sid in new_sessions:
            task_id = verifier.commit_session(sid)
            if task_id:
                verifier.poll_task_until_done(task_id)
        time.sleep(5)

        self.logger.info("[5/7] ")
        memory_found_a = OVSessionVerifier.find_new_or_updated_files(before_files, keyword=marker_a)
        memory_found_b = OVSessionVerifier.find_new_or_updated_files(before_files, keyword=marker_b)
        self.logger.info(f"  /'{marker_a}': {len(memory_found_a)}")
        self.logger.info(f"  /'{marker_b}': {len(memory_found_b)}")
        for mf in memory_found_a + memory_found_b:
            self.logger.info(f"  [{mf['status']}] {mf['path']}")
            if "content_preview" in mf:
                self.logger.info(f"  : {mf['content_preview'][:100]}")

        self.logger.info("[6/7]  session A ")
        response_a = self.send_and_retry_on_timeout(
            "",
            session_id=session_a,
            timeout=300,
        )
        self.assertAnyKeywordInResponse(
            response_a,
            [[marker_a, ""], [detail_a, "AI", "", "GPU"]],
            case_sensitive=False,
        )

        self.logger.info("[7/7]  session B ")
        response_b = self.send_and_retry_on_timeout(
            "",
            session_id=session_b,
            timeout=300,
        )
        self.assertAnyKeywordInResponse(
            response_b,
            [[marker_b, ""], [detail_b, "", ""]],
            case_sensitive=False,
        )


class TestCompactArchiveGeneration(BaseOpenClawCLITest):
    """
    compact() 
    compact  archive 
       commitTokenThreshold   archive  +  + 
    """

    def test_compact_produces_archive_on_threshold(self):
        """ compact  archive """
        session_id = self.generate_unique_session_id(prefix="compact_test")
        verifier = OVSessionVerifier()

        self.logger.info("[1/7]  OV session  +  mtime ")
        before_sessions = verifier.list_session_ids()
        before_files = OVSessionVerifier.snapshot_memory_files()

        self.logger.info("[2/7]  commitTokenThreshold")
        topics = [
            "",
            "",
            "",
            "10TB",
            "8",
            "",
        ]

        for i, topic in enumerate(topics):
            self.logger.info(f"   {i + 1}/{len(topics)} : {topic}")
            self.send_and_log(topic, session_id=session_id)
            time.sleep(3)

        self.logger.info("[3/7]  commit  archive + ")
        ov_session_id = verifier.find_new_session_id(before_sessions)
        if ov_session_id:
            task_id = verifier.commit_session(ov_session_id)
            if task_id:
                verifier.poll_task_until_done(task_id)
        time.sleep(5)

        self.logger.info("[4/7]  archive API ")
        if ov_session_id:
            has_archive = verifier.assert_archive_exists(ov_session_id)
            self.logger.info(f"  Archive : {has_archive}")
            if not has_archive:
                self.logger.warning("  Archive compact ")

        self.logger.info("[5/7] ")
        memory_found = OVSessionVerifier.find_new_or_updated_files(before_files, keyword="")
        self.logger.info(f"  /'': {len(memory_found)}")
        for mf in memory_found:
            self.logger.info(f"  [{mf['status']}] {mf['path']}")
            if "content_preview" in mf:
                self.logger.info(f"  : {mf['content_preview'][:100]}")
        if not memory_found:
            self.logger.warning("  /''")

        self.logger.info("[6/7]  archive agent ")
        response = self.send_and_retry_on_timeout(
            "",
            session_id=session_id,
            timeout=300,
        )
        self.assertAnyKeywordInResponse(
            response,
            [[""], [""]],
            case_sensitive=False,
        )

        self.logger.info("[7/7]  archive agent ")
        response2 = self.send_and_retry_on_timeout(
            "",
            session_id=session_id,
            timeout=300,
        )
        self.assertAnyKeywordInResponse(
            response2,
            [["8", ""], [""]],
            case_sensitive=False,
        )


class TestCrossSessionRecall(BaseOpenClawCLITest):
    """
     session recall 
     session A  session B  auto-recall 
    session A   commit +   session B    recall  + 
    """

    def test_cross_session_recall_works(self):
        """session A  session B  recall """
        unique_marker = ""
        unique_detail = ""

        session_a = self.generate_unique_session_id(prefix="recall_source")
        session_b = self.generate_unique_session_id(prefix="recall_target")
        verifier = OVSessionVerifier()

        self.logger.info("[1/7]  OV session  +  mtime ")
        before_sessions = verifier.list_session_ids()
        before_files = OVSessionVerifier.snapshot_memory_files()

        self.logger.info("[2/7]  session A ")
        self.send_and_log(
            f"{unique_marker}{unique_detail}PB",
            session_id=session_a,
        )

        self.smart_wait_for_sync(
            check_message=f"{unique_marker}",
            keywords=[""],
            timeout=30.0,
            session_id=session_a,
        )

        self.logger.info("[3/7]  commit ")
        ov_session_id = verifier.find_new_session_id(before_sessions)
        if ov_session_id:
            task_id = verifier.commit_session(ov_session_id)
            if task_id:
                result = verifier.poll_task_until_done(task_id)
                if result:
                    extracted = result.get("result", {}).get("memories_extracted", {})
                    self.logger.info(f"  : {extracted}")

        self.logger.info("[4/7] ")
        memory_found = OVSessionVerifier.find_new_or_updated_files(
            before_files, keyword=unique_marker
        )
        self.logger.info(f"  /'{unique_marker}': {len(memory_found)}")
        for mf in memory_found:
            self.logger.info(f"  [{mf['status']}] {mf['path']}")
            if "content_preview" in mf:
                self.logger.info(f"  : {mf['content_preview'][:100]}")
        if not memory_found:
            self.logger.warning(f"  /'{unique_marker}'")

        self.logger.info("[5/7] API ")
        if ov_session_id:
            has_memories = verifier.assert_memories_extracted(ov_session_id)
            self.logger.info(f"  : {has_memories}")

        self.logger.info("[6/7]  session B ")
        response = self.send_and_retry_on_timeout(
            f"{unique_marker}",
            session_id=session_b,
            timeout=300,
        )

        self.logger.info("[7/7]  session B  auto-recall  session A ")
        self.assertAnyKeywordInResponse(
            response,
            [[unique_marker]],
            case_sensitive=False,
        )
