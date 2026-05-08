"""
Memory V2 

- preferences () - User scope
- entities () - User scope
- events () - User scope
- profile () - User scope, 
- skills () - Agent scope
- tools () - Agent scope

 OpenClaw agent  OV API commit session 
OpenClaw Gateway  OV session ID sessions 
"""

import json
import os
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import requests
from utils.openclaw_cli_client import _wait_for_session_lock_release
from utils.test_utils import SessionIdManager

SERVER_URL = os.environ.get("SERVER_URL", "http://127.0.0.1:1933")
OPENVIKING_API_KEY = os.environ.get("OPENVIKING_API_KEY", "test-root-api-key")
OPENVIKING_ACCOUNT = os.environ.get("OPENVIKING_ACCOUNT", "default")
OPENVIKING_USER = os.environ.get("OPENVIKING_USER", "default")
TASK_POLL_INTERVAL = 5
TASK_POLL_MAX_WAIT = 120
OV_MODE = os.environ.get("OV_MODE", "local")


def _is_remote_mode() -> bool:
    return OV_MODE == "remote" or SERVER_URL not in (
        "http://127.0.0.1:1933",
        "http://localhost:1933",
    )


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


def get_viking_data_dir() -> Path:
    """ viking user scope memories"""
    if os.environ.get("VIKING_DATA_DIR"):
        return (
            Path(os.environ["VIKING_DATA_DIR"])
            / "viking"
            / "default"
            / "user"
            / "default"
            / "memories"
        )

    project_root = Path(__file__).parent.parent.parent.parent.parent
    project_data_dir = (
        project_root / ".openviking_data" / "viking" / "default" / "user" / "default" / "memories"
    )
    if project_data_dir.exists():
        return project_data_dir

    config_candidates = [
        project_root / "ov.conf.temp",
        project_root / "ov.conf",
        Path.home() / ".openviking" / "ov.conf",
    ]
    for config_path in config_candidates:
        if config_path.exists():
            try:
                with open(config_path, "r") as f:
                    config = json.load(f)
                workspace = config.get("storage", {}).get("workspace") or config.get(
                    "agfs", {}
                ).get("path")
                if workspace:
                    return Path(workspace) / "viking" / "default" / "user" / "default" / "memories"
            except Exception:
                pass

    cwd_data_dir = (
        Path.cwd() / ".openviking_data" / "viking" / "default" / "user" / "default" / "memories"
    )
    if cwd_data_dir.exists():
        return cwd_data_dir

    return Path.home() / ".openviking_data" / "viking" / "default" / "user" / "default" / "memories"


class OpenVikingAPIClient:
    """OV API """

    def __init__(self, server_url: str = SERVER_URL, api_key: str = OPENVIKING_API_KEY):
        self.server_url = server_url
        self.api_key = api_key
        self.headers = _get_api_headers()

    def list_session_ids(self) -> Set[str]:
        """ OV session ID """
        try:
            resp = requests.get(
                f"{self.server_url}/api/v1/sessions",
                headers=self.headers,
                timeout=10,
            )
            if resp.status_code != 200:
                return set()
            sessions = resp.json().get("result", [])
            return {s["session_id"] for s in sessions}
        except Exception:
            return set()

    def find_new_session_id(self, before_ids: Set[str]) -> Optional[str]:
        """ session  session ID"""
        after_ids = self.list_session_ids()
        new_ids = after_ids - before_ids
        if new_ids:
            return new_ids.pop()
        return None

    def find_session_by_id(self, session_id: str) -> Optional[str]:
        """ session ID  OV """
        try:
            resp = requests.get(
                f"{self.server_url}/api/v1/sessions/{session_id}",
                headers=self.headers,
                timeout=10,
            )
            if resp.status_code == 200:
                return session_id
        except Exception:
            pass
        return None

    def find_session_with_most_messages(
        self, candidate_ids: Optional[Set[str]] = None
    ) -> Optional[str]:
        """ session  session"""
        try:
            resp = requests.get(
                f"{self.server_url}/api/v1/sessions",
                headers=self.headers,
                timeout=10,
            )
            if resp.status_code != 200:
                return None
            sessions = resp.json().get("result", [])
            best_id = None
            best_pending = -1
            for s in sessions:
                sid = s["session_id"]
                if candidate_ids and sid not in candidate_ids:
                    continue
                try:
                    detail_resp = requests.get(
                        f"{self.server_url}/api/v1/sessions/{sid}",
                        headers=self.headers,
                        timeout=5,
                    )
                    if detail_resp.status_code == 200:
                        pending = detail_resp.json().get("result", {}).get("pending_tokens", 0)
                        if pending > best_pending:
                            best_pending = pending
                            best_id = sid
                except Exception:
                    continue
            return best_id
        except Exception:
            return None

    def commit_session(self, session_id: str) -> Dict[str, Any]:
        resp = requests.post(
            f"{self.server_url}/api/v1/sessions/{session_id}/commit",
            headers=self.headers,
            timeout=30,
        )
        return {"status_code": resp.status_code, "data": resp.json() if resp.text else {}}

    def get_task(self, task_id: str) -> Dict[str, Any]:
        resp = requests.get(
            f"{self.server_url}/api/v1/tasks/{task_id}",
            headers=self.headers,
            timeout=10,
        )
        return {"status_code": resp.status_code, "data": resp.json() if resp.text else {}}

    def poll_task_until_done(
        self, task_id: str, max_wait: int = TASK_POLL_MAX_WAIT
    ) -> Dict[str, Any]:
        start = time.time()
        while time.time() - start < max_wait:
            task_resp = self.get_task(task_id)
            if task_resp["status_code"] != 200:
                time.sleep(TASK_POLL_INTERVAL)
                continue
            task_data = task_resp["data"].get("result", {})
            status = task_data.get("status", "unknown")
            if status in ("completed", "failed"):
                return task_data
            time.sleep(TASK_POLL_INTERVAL)
        return {"status": "timeout", "task_id": task_id}

    def get_memory_stats(self) -> Dict[str, Any]:
        try:
            resp = requests.get(
                f"{self.server_url}/api/v1/stats/memories",
                headers=self.headers,
                timeout=10,
            )
            if resp.status_code != 200:
                return {}
            return resp.json().get("result", {})
        except Exception:
            return {}

    def search_memories(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        try:
            resp = requests.post(
                f"{self.server_url}/api/v1/search/find",
                headers=self.headers,
                json={"query": query, "limit": limit},
                timeout=15,
            )
            if resp.status_code != 200:
                return []
            return resp.json().get("result", {}).get("memories", [])
        except Exception:
            return []

    def list_memory_files(self, memory_type: str) -> List[str]:
        try:
            uri = f"viking://user/default/memories/{memory_type}"
            resp = requests.get(
                f"{self.server_url}/api/v1/fs/ls",
                headers=self.headers,
                params={"uri": uri, "recursive": "true", "simple": "true"},
                timeout=10,
            )
            if resp.status_code != 200:
                return []
            result = resp.json().get("result", [])
            if isinstance(result, list):
                return [str(r) for r in result if str(r).endswith(".md")]
            return []
        except Exception:
            return []


class MemoryV2TestSuite:
    """Memory V2  - OpenClaw  + OV API commit"""

    def __init__(self):
        self.test_scenarios = self._create_test_scenarios()
        self.viking_data_dir = get_viking_data_dir()
        self.api = OpenVikingAPIClient()

    def _create_test_scenarios(self) -> List[Dict[str, Any]]:
        return [
            {
                "name": "preferences",
                "description": "",
                "test_message": "PythonVS Code",
                "memory_type": "preferences",
            },
            {
                "name": "entities",
                "description": "",
                "test_message": "28",
                "memory_type": "entities",
            },
            {
                "name": "events",
                "description": "",
                "test_message": "250",
                "memory_type": "events",
            },
            {
                "name": "profile",
                "description": "",
                "test_message": "10PythonGo",
                "memory_type": "profile",
            },
            {
                "name": "skills",
                "description": "",
                "test_message": "DockerKubernetesCI/CD",
                "memory_type": "skills",
            },
            {
                "name": "tools",
                "description": "",
                "test_message": "GitJenkinsPrometheusGrafana",
                "memory_type": "tools",
            },
        ]

    def run_openclaw_command(self, message: str, session_id: str) -> Dict[str, Any]:
        """ openclaw agent """
        _wait_for_session_lock_release(session_id)

        cmd = [
            "openclaw",
            "agent",
            "--session-id",
            session_id,
            "--message",
            message,
            "--json",
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=180)

        _wait_for_session_lock_release(session_id)

        if result.returncode != 0:
            raise Exception(f"OpenClaw command failed: {result.stderr}")

        try:
            return json.loads(result.stdout)
        except json.JSONDecodeError:
            return {"raw_output": result.stdout}

    def _snapshot_all_memory_files(self) -> Dict[str, float]:
        """  mtime"""
        files: Dict[str, float] = {}

        # user scope: preferences, entities, events, profile
        for md_file in self.viking_data_dir.rglob("*.md"):
            files[str(md_file)] = md_file.stat().st_mtime

        # agent scope: skills, tools
        agent_base_dir = self.viking_data_dir.parent.parent.parent / "agent"
        if agent_base_dir.exists():
            for md_file in agent_base_dir.rglob("*.md"):
                files[str(md_file)] = md_file.stat().st_mtime

        return files

    def check_memory_files(
        self, memory_type: str, before_files: Dict[str, float]
    ) -> Dict[str, Any]:
        """ commit """
        result = {
            "memory_type": memory_type,
            "found": False,
            "new_files": [],
            "modified_files": [],
            "all_files": [],
        }

        if _is_remote_mode():
            return self._check_memory_files_remote(memory_type, before_files)

        target_result = self._check_target_type(memory_type, before_files)
        result["new_files"].extend(target_result["new_files"])
        result["modified_files"].extend(target_result["modified_files"])
        result["all_files"].extend(target_result["all_files"])

        if target_result["found"]:
            result["found"] = True
            return result

        print(f"   {memory_type} ...")
        after_files = self._snapshot_all_memory_files()

        for file_str, new_mtime in after_files.items():
            if file_str not in before_files:
                result["found"] = True
                result["new_files"].append(file_str)
                rel_path = self._relative_display(file_str)
                print(f"   : {rel_path}")
            else:
                old_mtime = before_files[file_str]
                if new_mtime > old_mtime:
                    result["found"] = True
                    result["modified_files"].append(file_str)
                    rel_path = self._relative_display(file_str)
                    print(f"   : {rel_path}")

        if not result["found"]:
            print("   ")
        return result

    def _check_memory_files_remote(
        self, memory_type: str, before_files: Dict[str, float]
    ) -> Dict[str, Any]:
        """ OV API """
        result = {
            "memory_type": memory_type,
            "found": False,
            "new_files": [],
            "modified_files": [],
            "all_files": [],
        }

        print("  []  OV API ...")

        before_uris = set(before_files.get("_remote_uris", []))
        before_count = before_files.get("_remote_category_count", 0)

        after_files_list = self.api.list_memory_files(memory_type)
        after_uris = set(after_files_list)
        new_uris = after_uris - before_uris

        stats = self.api.get_memory_stats()
        by_category = stats.get("by_category", {})
        after_count = by_category.get(memory_type, 0)
        count_diff = after_count - before_count
        print(
            f"  /api/v1/stats/memories  {memory_type}: {before_count}  {after_count} (: {count_diff})"
        )
        print(
            f"  /api/v1/fs/ls  {memory_type}:  {len(before_uris)}  {len(after_uris)} (: {len(new_uris)})"
        )

        if new_uris:
            result["found"] = True
            result["new_files"] = list(new_uris)
            print(f"   {memory_type}  {len(new_uris)} ")
            for uri in list(new_uris)[:3]:
                print(f"    + {uri}")

        if count_diff > 0:
            result["found"] = True
            print(f"   {memory_type}  {count_diff} ")

        if not result["found"]:
            scenario = next(
                (s for s in self.test_scenarios if s["memory_type"] == memory_type), None
            )
            if scenario:
                search_keywords = scenario["test_message"][:30]
                memories = self.api.search_memories(search_keywords, limit=5)
                if memories:
                    result["found"] = True
                    result["new_files"] = [m.get("uri", "") for m in memories]
                    print(f"    search/find  {len(memories)} ")
                    for m in memories[:3]:
                        uri = m.get("uri", "")
                        score = m.get("score", 0)
                        abstract = (m.get("abstract", "") or "")[:60]
                        print(f"    - {uri} (score={score:.3f}) {abstract}...")

        if not result["found"]:
            print(f"   {memory_type}  ()")
        return result

    def _relative_display(self, file_str: str) -> str:
        """"""
        try:
            base = self.viking_data_dir.parent.parent.parent
            return str(Path(file_str).relative_to(base))
        except ValueError:
            return Path(file_str).name

    def _check_target_type(
        self, memory_type: str, before_files: Dict[str, float]
    ) -> Dict[str, Any]:
        """ memory_type """
        result: Dict[str, Any] = {
            "found": False,
            "new_files": [],
            "modified_files": [],
            "all_files": [],
        }

        if memory_type == "profile":
            profile_file = self.viking_data_dir / "profile.md"
            if profile_file.exists():
                file_str = str(profile_file)
                result["all_files"].append(file_str)
                if file_str not in before_files:
                    result["found"] = True
                    result["new_files"].append(file_str)
                    print(f"    profile : {profile_file}")
                else:
                    old_mtime = before_files[file_str]
                    new_mtime = profile_file.stat().st_mtime
                    if new_mtime > old_mtime:
                        result["found"] = True
                        result["modified_files"].append(file_str)
                        print("   profile  (mtime )")
                    else:
                        print(f"   profile : {profile_file}")
            else:
                print(f"   profile : {profile_file}")
            return result

        if memory_type in ["skills", "tools"]:
            agent_base_dir = self.viking_data_dir.parent.parent.parent / "agent"
            if not agent_base_dir.exists():
                print(f"   agent : {agent_base_dir}")
                return result

            search_types = [memory_type]
            if memory_type == "tools":
                search_types = ["tools", "skills"]

            for agent_space_dir in sorted(agent_base_dir.iterdir()):
                if not agent_space_dir.is_dir() or agent_space_dir.name.startswith("."):
                    continue
                for search_type in search_types:
                    memory_dir = agent_space_dir / "memories" / search_type
                    if not memory_dir.exists():
                        continue

                    for md_file in sorted(memory_dir.glob("*.md")):
                        file_str = str(md_file)
                        result["all_files"].append(file_str)
                        if file_str not in before_files:
                            result["found"] = True
                            result["new_files"].append(file_str)
                            print(f"   : {md_file.name} ( {search_type}/ )")
                        else:
                            old_mtime = before_files[file_str]
                            new_mtime = md_file.stat().st_mtime
                            if new_mtime > old_mtime:
                                result["found"] = True
                                result["modified_files"].append(file_str)
                                print(
                                    f"   : {md_file.name} ( {search_type}/ )"
                                )

            if not result["found"]:
                if result["all_files"]:
                    print(f"   {memory_type} ")
                else:
                    print(f"    {memory_type} ")
            return result

        # user scope: preferences, entities, events
        memory_dir = self.viking_data_dir / memory_type
        if not memory_dir.exists():
            print(f"   : {memory_dir}")
            return result

        for md_file in sorted(memory_dir.rglob("*.md")):
            file_str = str(md_file)
            result["all_files"].append(file_str)
            if file_str not in before_files:
                result["found"] = True
                result["new_files"].append(file_str)
                rel = md_file.relative_to(memory_dir)
                print(f"   : {rel}")
            else:
                old_mtime = before_files[file_str]
                new_mtime = md_file.stat().st_mtime
                if new_mtime > old_mtime:
                    result["found"] = True
                    result["modified_files"].append(file_str)
                    rel = md_file.relative_to(memory_dir)
                    print(f"   : {rel}")

        if not result["found"]:
            if result["all_files"]:
                print(f"   {memory_type} ")
            else:
                print(f"    {memory_type} ")
        return result

    def test_single_scenario(self, scenario: Dict[str, Any]) -> Tuple[bool, Dict[str, Any]]:
        """OpenClaw   OV API commit    """
        print(f"\n{'=' * 60}")
        print(f": {scenario['name']} - {scenario['description']}")
        print(f"{'=' * 60}")

        result = {
            "scenario": scenario["name"],
            "description": scenario["description"],
            "memory_type": scenario["memory_type"],
            "steps": {},
        }

        try:
            scenario_session_id = SessionIdManager.generate_session_id(
                prefix=f"memv2_{scenario['name']}"
            )

            print("\n[ 1/5] ")
            before_session_ids = self.api.list_session_ids()
            if _is_remote_mode():
                before_stats = self.api.get_memory_stats()
                before_count = before_stats.get("by_category", {}).get(scenario["memory_type"], 0)
                before_uris = self.api.list_memory_files(scenario["memory_type"])
                before_memory_files = {
                    "_remote_uris": before_uris,
                    "_remote_category_count": before_count,
                }
                print(f"   session : {len(before_session_ids)}")
                print(f"  [] : {before_stats.get('by_category', {})}")
                print(
                    f"  [] {scenario['memory_type']} : {len(before_uris)}, : {before_count}"
                )
            else:
                before_memory_files = self._snapshot_all_memory_files()
                print(f"   session : {len(before_session_ids)}")
                print(f"  : {len(before_memory_files)}")
            print(f"   session ID: {scenario_session_id}")
            result["steps"]["snapshot"] = "success"

            print("\n[ 2/5]  OpenClaw ")
            print(f"  : {scenario['test_message'][:50]}...")
            self.run_openclaw_command(scenario["test_message"], scenario_session_id)
            print(" OpenClaw ")
            result["steps"]["openclaw_chat"] = "success"
            time.sleep(8)

            print("\n[ 3/5]  OV session  commit")
            ov_session_id = self.api.find_new_session_id(before_session_ids)
            if not ov_session_id:
                print("    session OV auto-capture  session...")
                for retry in range(3):
                    time.sleep(5)
                    ov_session_id = self.api.find_new_session_id(before_session_ids)
                    if ov_session_id:
                        print(f"    {retry + 1}  session")
                        break
                all_session_ids = self.api.list_session_ids()
                committed_any = False
                for sid in all_session_ids:
                    try:
                        commit_resp = self.api.commit_session(sid)
                        commit_data = commit_resp.get("data") or {}
                        commit_result = commit_data.get("result") or {}
                        task_id = commit_result.get("task_id")
                        if task_id:
                            print(f"   Commit session {sid[:8]}...  (task_id: {task_id})")
                            ov_session_id = sid
                            committed_any = True
                            break
                    except Exception:
                        continue
                if not committed_any:
                    print("    session commit  task_id commit")
                    result["steps"]["commit"] = "skipped"
                    result["ov_session_id"] = None
                    print("\n[ 4/5]  ( commit)")
                    print("\n[ 5/5] ")
                    memory_files_result = self.check_memory_files(
                        scenario["memory_type"], before_memory_files
                    )
                    result["memory_files"] = memory_files_result
                    if memory_files_result["found"]:
                        result["steps"]["memory_files"] = "success"
                        result["status"] = "passed"
                        return True, result
                    else:
                        result["steps"]["memory_files"] = "failed"
                        result["status"] = "failed"
                        result["error"] = f"{scenario['memory_type']}:  commit "
                        return False, result

            print(f"  OV session ID: {ov_session_id}")
            commit_resp = self.api.commit_session(ov_session_id)
            commit_data = commit_resp.get("data") or {}
            commit_result = commit_data.get("result") or {}
            task_id = commit_result.get("task_id")

            if commit_resp.get("status_code") == 404:
                print("   OV session  (404) commit")
                result["steps"]["commit"] = "skipped_404"
                result["ov_session_id"] = None
                print("\n[ 4/5]  (session )")
                print("\n[ 5/5] ")
                memory_files_result = self.check_memory_files(
                    scenario["memory_type"], before_memory_files
                )
                result["memory_files"] = memory_files_result
                if memory_files_result["found"]:
                    result["steps"]["memory_files"] = "success"
                    result["status"] = "passed"
                    return True, result
                else:
                    result["steps"]["memory_files"] = "failed"
                    result["status"] = "failed"
                    result["error"] = f"{scenario['memory_type']}: OV session 404 "
                    return False, result

            if not task_id and commit_result.get("status") == "accepted":
                print("   Commit  accepted  task_id...")
                follow_ups = [
                    "",
                    "",
                ]
                for follow_up in follow_ups:
                    try:
                        self.run_openclaw_command(follow_up, scenario_session_id)
                        time.sleep(2)
                    except Exception:
                        pass
                commit_resp = self.api.commit_session(ov_session_id)
                commit_data = commit_resp.get("data") or {}
                commit_result = commit_data.get("result") or {}
                task_id = commit_result.get("task_id")

            if commit_resp.get("status_code") == 200 and task_id:
                print(f" Commit  (task_id: {task_id})")
                result["steps"]["commit"] = "success"
                result["ov_session_id"] = ov_session_id
                result["task_id"] = task_id
            elif commit_resp.get("status_code") == 200 and not task_id:
                print("   Commit  task_id=None")
                result["steps"]["commit"] = "accepted_no_task"
                result["ov_session_id"] = ov_session_id
                result["steps"]["memory_extraction"] = "skipped"
                print("\n[ 4/5]  ( task_id)")
                print("\n[ 5/5] ")
                memory_files_result = self.check_memory_files(
                    scenario["memory_type"], before_memory_files
                )
                result["memory_files"] = memory_files_result
                if memory_files_result["found"]:
                    result["steps"]["memory_files"] = "success"
                    result["status"] = "passed"
                    return True, result
                else:
                    result["steps"]["memory_files"] = "failed"
                    result["status"] = "failed"
                    result["error"] = f"{scenario['memory_type']}: Commit  task_id "
                    return False, result
            else:
                print(f" Commit : {commit_resp}")
                result["steps"]["commit"] = "failed"
                result["status"] = "failed"
                result["error"] = f"Commit : {commit_resp}"
                return False, result

            print(f"\n[ 4/5]  ( task_id: {task_id})")
            task_result = self.api.poll_task_until_done(task_id)
            task_status = task_result.get("status", "unknown")
            memories_extracted = task_result.get("result", {}).get("memories_extracted", {})
            token_usage = task_result.get("result", {}).get("token_usage", {})

            print(f"  : {task_status}")
            print(f"  : {memories_extracted}")
            if token_usage:
                llm_tokens = token_usage.get("llm", {}).get("total_tokens", 0)
                print(f"  LLM token : {llm_tokens}")

            if task_status == "completed":
                total_extracted = (
                    sum(len(v) if isinstance(v, list) else v for v in memories_extracted.values())
                    if memories_extracted
                    else 0
                )
                if total_extracted > 0:
                    print(f"  {total_extracted} ")
                    result["steps"]["memory_extraction"] = "success"
                else:
                    print("  (VLM  JSON)")
                    result["steps"]["memory_extraction"] = "empty"
            elif task_status == "failed":
                error_msg = task_result.get("error", "unknown error")
                print(f" : {error_msg}")
                result["steps"]["memory_extraction"] = "failed"
            else:
                print(" ")
                result["steps"]["memory_extraction"] = "timeout"

            result["task_result"] = task_result

            print("\n[ 5/5] ")
            memory_files_result = self.check_memory_files(
                scenario["memory_type"], before_memory_files
            )
            result["memory_files"] = memory_files_result

            if memory_files_result["found"]:
                new_count = len(memory_files_result["new_files"])
                mod_count = len(memory_files_result["modified_files"])
                print(f"  {new_count}  {mod_count} ")
                result["steps"]["memory_files"] = "success"
            else:
                print(" ")
                result["steps"]["memory_files"] = "failed"

            extraction_ok = result["steps"].get("memory_extraction") == "success"
            files_ok = result["steps"].get("memory_files") == "success"

            if extraction_ok and files_ok:
                result["status"] = "passed"
                return True, result
            else:
                reasons = []
                if not extraction_ok:
                    reasons.append("")
                if not files_ok:
                    reasons.append("")
                result["status"] = "failed"
                result["error"] = f"{scenario['memory_type']}: {', '.join(reasons)}"
                return False, result

        except Exception as e:
            print(f"\n : {e}")
            result["status"] = "error"
            result["error"] = str(e)
            return False, result

    def run_full_test_suite(self) -> Dict[str, Any]:
        """"""
        print("\n" + "=" * 60)
        print("Memory V2 ")
        print("  : OpenClaw agent")
        print("  Commit : OV API")
        print("=" * 60)
        print(f"\n: {len(self.test_scenarios)}")
        print(f": {', '.join([s['memory_type'] for s in self.test_scenarios])}")
        print(f": {self.viking_data_dir}")
        print(f"OV Server: {SERVER_URL}")

        results = {
            "total_scenarios": len(self.test_scenarios),
            "scenarios": [],
            "summary": {"passed": 0, "failed": 0, "error": 0},
        }

        for scenario in self.test_scenarios:
            passed, result = self.test_single_scenario(scenario)
            results["scenarios"].append(result)

            if result["status"] == "passed":
                results["summary"]["passed"] += 1
            elif result["status"] == "failed":
                results["summary"]["failed"] += 1
            else:
                results["summary"]["error"] += 1

        print("\n" + "=" * 60)
        print("")
        print("=" * 60)
        print(f": {results['total_scenarios']}")
        print(f": {results['summary']['passed']}")
        print(f": {results['summary']['failed']}")
        print(f": {results['summary']['error']}")

        pass_rate = results["summary"]["passed"] / results["total_scenarios"]
        print(f"\n: {pass_rate * 100:.1f}%")

        if pass_rate >= 0.7:
            print("\n Memory V2 ")
        else:
            print("\n Memory V2 ")

        return results


SCENARIO_MAP = {
    "preferences": {
        "name": "preferences",
        "description": "",
        "test_message": "PythonVS Code",
        "memory_type": "preferences",
    },
    "entities": {
        "name": "entities",
        "description": "",
        "test_message": "28",
        "memory_type": "entities",
    },
    "events": {
        "name": "events",
        "description": "",
        "test_message": "250",
        "memory_type": "events",
    },
    "profile": {
        "name": "profile",
        "description": "",
        "test_message": "10PythonGo",
        "memory_type": "profile",
    },
    "skills": {
        "name": "skills",
        "description": "",
        "test_message": "DockerKubernetesCI/CD",
        "memory_type": "skills",
    },
    "tools": {
        "name": "tools",
        "description": "",
        "test_message": "GitJenkinsPrometheusGrafana",
        "memory_type": "tools",
    },
}


def _run_single_memory_test(scenario_key: str):
    tester = MemoryV2TestSuite()
    scenario = SCENARIO_MAP[scenario_key]
    passed, result = tester.test_single_scenario(scenario)
    assert passed, f"{scenario['name']} : {result.get('error', '')}"


def test_memory_v2_preferences():
    _run_single_memory_test("preferences")


def test_memory_v2_entities():
    _run_single_memory_test("entities")


def test_memory_v2_events():
    _run_single_memory_test("events")


def test_memory_v2_profile():
    _run_single_memory_test("profile")


def test_memory_v2_skills():
    _run_single_memory_test("skills")


def test_memory_v2_tools():
    _run_single_memory_test("tools")


if __name__ == "__main__":
    """"""
    tester = MemoryV2TestSuite()
    results = tester.run_full_test_suite()

    print("\n" + "=" * 60)
    print("")
    print("=" * 60)

    for scenario in results["scenarios"]:
        status_icon = "" if scenario["status"] == "passed" else ""
        print(f"\n{status_icon} {scenario['scenario']}: {scenario['status']}")
        steps = scenario.get("steps", {})
        for step_name, step_status in steps.items():
            step_icon = (
                "" if step_status in ("success",) else "" if step_status == "empty" else ""
            )
            print(f"  {step_icon} {step_name}: {step_status}")
        if scenario.get("error"):
            print(f"  : {scenario['error']}")

    exit(0 if results["summary"]["passed"] >= results["total_scenarios"] * 0.7 else 1)
