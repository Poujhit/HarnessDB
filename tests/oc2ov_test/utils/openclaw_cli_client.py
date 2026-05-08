"""
OpenClaw CLI  -  openclaw agent 
"""

import glob
import json
import logging
import os
import subprocess
import time
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

OPENCLAW_HOME = os.path.expanduser("~/.openclaw")
SESSION_LOCK_TIMEOUT = 15
SESSION_LOCK_POLL_INTERVAL = 0.5


def _find_session_lock(session_id: str) -> Optional[str]:
    for pattern in [
        os.path.join(OPENCLAW_HOME, "agents", "*", "sessions", f"{session_id}.jsonl.lock"),
        os.path.join(OPENCLAW_HOME, "agents", "main", "sessions", f"{session_id}.jsonl.lock"),
    ]:
        matches = glob.glob(pattern)
        if matches:
            return matches[0]
    return None


def _wait_for_session_lock_release(session_id: str, timeout: float = SESSION_LOCK_TIMEOUT) -> bool:
    lock_path = _find_session_lock(session_id)
    if lock_path is None:
        return True
    start = time.time()
    while time.time() - start < timeout:
        if not os.path.exists(lock_path):
            logger.info(f"Session lock released: {lock_path}")
            return True
        time.sleep(SESSION_LOCK_POLL_INTERVAL)
    logger.warning(f"Session lock still held after {timeout}s: {lock_path}")
    return False


class OpenClawCLIClient:
    """
    OpenClaw CLI 
    """

    def __init__(self, session_id: Optional[str] = None):
        """
        
        """
        self.session_id = session_id or "test_session_default"
        self.timeout = 180

    def send_message(
        self,
        message: str,
        session_id: Optional[str] = None,
        agent_id: Optional[str] = None,
        timeout: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
         openclaw agent 
        """
        target_session_id = session_id or self.session_id
        cmd_timeout = timeout or self.timeout

        cmd = [
            "openclaw",
            "agent",
            "--session-id",
            target_session_id,
            "--message",
            message,
            "--json",
        ]

        if agent_id:
            cmd.insert(2, "--agent")
            cmd.insert(3, agent_id)

        try:
            logger.info("=" * 80)
            logger.info("  CLI  OpenClaw")
            logger.info("=" * 80)
            logger.info(f"Session ID: {target_session_id}")
            logger.info(f"Agent ID: {agent_id or 'default'}")
            logger.info(f": {message}")
            logger.info(f": {' '.join(cmd)}")

            lock_released = _wait_for_session_lock_release(target_session_id)
            if not lock_released:
                logger.warning("Session lock not released, request may fail with lock timeout")

            logger.info(f"  (: {cmd_timeout})...")

            result = subprocess.run(cmd, capture_output=True, text=True, timeout=cmd_timeout)

            logger.info(f"  - : {result.returncode}")

            _wait_for_session_lock_release(target_session_id)

            if result.returncode != 0:
                error_msg = f": {result.stderr}"
                logger.error("=" * 80)
                logger.error(error_msg)
                logger.error("=" * 80)
                return {"error": error_msg, "success": False}

            if not result.stdout.strip():
                error_msg = ""
                logger.error("=" * 80)
                logger.error(error_msg)
                logger.error("=" * 80)
                return {"error": error_msg, "success": False}

            try:
                response_data = json.loads(result.stdout)
            except json.JSONDecodeError:
                response_text = result.stdout.strip()
                response_data = {"output": response_text, "success": True}

            logger.info("=" * 80)
            logger.info(" OpenClaw :")
            logger.info("=" * 80)

            if isinstance(response_data, dict):
                logger.info(json.dumps(response_data, ensure_ascii=False, indent=2))
            else:
                logger.info(str(response_data))

            logger.info("=" * 80)

            return response_data

        except subprocess.TimeoutExpired:
            error_msg = f" (: {cmd_timeout})"
            logger.error("=" * 80)
            logger.error(error_msg)
            logger.error("=" * 80)
            return {"error": error_msg, "success": False}
        except Exception as e:
            error_msg = f": {str(e)}"
            logger.error("=" * 80)
            logger.error(error_msg)
            logger.error("=" * 80)
            return {"error": error_msg, "success": False}
