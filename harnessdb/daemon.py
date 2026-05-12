from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlparse

from harnessdb.dashboard import (
    api_prepare_context,
    api_add_skill,
    api_project_tree,
    api_project_memories,
    api_project_status,
    api_read_resource,
    api_remember_decision,
    api_recursive_retrieve,
    api_search_project,
    dashboard_html,
)
from harnessdb.daemon_config import load_daemon_config, save_daemon_config
from harnessdb.mcp import handle_jsonrpc


def is_pid_running(pid: int | None) -> bool:
    if not pid:
        return False
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


def daemon_status() -> dict[str, Any]:
    config = load_daemon_config()
    running = is_pid_running(config.get("pid"))
    base_url = f"http://{config['host']}:{config['port']}"
    return {
        "running": running,
        "host": config["host"],
        "port": config["port"],
        "pid": config.get("pid") if running else None,
        "base_url": base_url,
        "mcp_url": f"{base_url}/mcp",
        "dashboard_url": f"{base_url}/dashboard",
    }


def start_daemon(*, foreground: bool = False, port: int | None = None) -> dict[str, Any]:
    config = load_daemon_config()
    if port is not None:
        config["port"] = port
    if is_pid_running(config.get("pid")) and not foreground:
        return daemon_status()
    if foreground:
        config["pid"] = os.getpid()
        save_daemon_config(config)
        run_http_server(config["host"], int(config["port"]), config["token"])
        return daemon_status()

    command = [
        sys.executable,
        "-m",
        "harnessdb.cli",
        "daemon",
        "start",
        "--foreground",
    ]
    if port is not None:
        command.extend(["--port", str(port)])
    process = subprocess.Popen(
        command,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    config["pid"] = process.pid
    save_daemon_config(config)
    return daemon_status()


def stop_daemon() -> dict[str, Any]:
    config = load_daemon_config()
    pid = config.get("pid")
    if is_pid_running(pid):
        os.kill(int(pid), signal.SIGTERM)
    config["pid"] = None
    save_daemon_config(config)
    return daemon_status()


def restart_daemon(*, port: int | None = None) -> dict[str, Any]:
    stop_daemon()
    return start_daemon(port=port)


def run_http_server(host: str, port: int, token: str) -> None:
    class Handler(HarnessDBHandler):
        daemon_token = token

    server = ThreadingHTTPServer((host, port), Handler)
    try:
        server.serve_forever()
    finally:
        server.server_close()


class HarnessDBHandler(BaseHTTPRequestHandler):
    daemon_token = ""

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        project_id = (query.get("project") or [None])[0]
        if parsed.path == "/health":
            self._send_json({"ok": True, **daemon_status()})
            return
        if parsed.path == "/" or parsed.path == "/dashboard":
            self._send_bytes(dashboard_html(project_id), content_type="text/html; charset=utf-8")
            return
        if parsed.path == "/api/projects":
            from harnessdb.project import ProjectRegistry

            self._send_json({"projects": [project.__dict__ for project in ProjectRegistry().list_projects()]})
            return
        if parsed.path == "/api/project/status":
            self._send_api(lambda: api_project_status(project_id))
            return
        if parsed.path == "/api/project/memories":
            self._send_api(lambda: api_project_memories(project_id))
            return
        if parsed.path == "/api/project/search":
            search_query = (query.get("query") or [""])[0]
            self._send_api(lambda: api_search_project(project_id, search_query))
            return
        if parsed.path == "/api/project/retrieve":
            search_query = (query.get("query") or [""])[0]
            self._send_api(lambda: api_recursive_retrieve(project_id, search_query))
            return
        if parsed.path == "/api/project/tree":
            self._send_api(lambda: api_project_tree(project_id))
            return
        if parsed.path == "/api/project/resource":
            uri = (query.get("uri") or [""])[0]
            self._send_api(lambda: api_read_resource(project_id, uri))
            return
        self._send_json({"error": "not found"}, status=404)

    def do_POST(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path == "/mcp" and not self._authorized():
            self._send_json({"error": "unauthorized"}, status=401)
            return
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8") or "{}")
        except json.JSONDecodeError as exc:
            self._send_json({"error": f"invalid JSON: {exc}"}, status=400)
            return
        query = parse_qs(parsed.query)
        project_id = (query.get("project") or [None])[0]
        if parsed.path == "/mcp":
            if isinstance(payload, list):
                response = [handle_jsonrpc(item, project_id=project_id) for item in payload]
            else:
                response = handle_jsonrpc(payload, project_id=project_id)
            self._send_json(response)
            return
        if parsed.path == "/api/project/context":
            self._send_api(lambda: api_prepare_context(project_id, payload))
            return
        if parsed.path == "/api/project/memories":
            self._send_api(lambda: api_remember_decision(project_id, payload))
            return
        if parsed.path == "/api/project/skills":
            self._send_api(lambda: api_add_skill(project_id, payload))
            return
        self._send_json({"error": "not found"}, status=404)

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return

    def _authorized(self) -> bool:
        auth = self.headers.get("Authorization", "")
        return auth == f"Bearer {self.daemon_token}"

    def _send_json(self, payload: Any, *, status: int = 200) -> None:
        body = json.dumps(payload, indent=2, sort_keys=True).encode("utf-8")
        self._send_bytes(body, status=status, content_type="application/json")

    def _send_api(self, handler) -> None:  # noqa: ANN001
        try:
            self._send_json(handler())
        except Exception as exc:  # noqa: BLE001
            self._send_json({"error": str(exc)}, status=400)

    def _send_bytes(
        self,
        body: bytes,
        *,
        status: int = 200,
        content_type: str = "application/octet-stream",
    ) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
