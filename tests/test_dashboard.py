from __future__ import annotations

import json
import threading
import urllib.request

from harnessdb.daemon import run_http_server
from harnessdb.daemon_config import load_daemon_config
from harnessdb.project import init_project


def test_dashboard_html_and_project_apis(tmp_path, monkeypatch):
    monkeypatch.setenv("HARNESSDB_HOME", str(tmp_path / "home"))
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    (workspace / "app.py").write_text("def dashboard():\n    return 'ok'\n")
    project = init_project(workspace)
    config = load_daemon_config()

    server = threading.Thread(
        target=run_http_server,
        args=(config["host"], config["port"], config["token"]),
        daemon=True,
    )
    server.start()
    base = f"http://{config['host']}:{config['port']}"

    html = urllib.request.urlopen(f"{base}/dashboard?project={project.project_id}", timeout=5).read().decode()
    assert "HarnessDB" in html
    assert project.project_id in html

    status = _json_get(f"{base}/api/project/status?project={project.project_id}")
    assert status["project_id"] == project.project_id
    assert status["file_count_sample"] == 1

    context = _json_post(
        f"{base}/api/project/context?project={project.project_id}",
        {"task": "dashboard"},
    )
    assert context["uri"].startswith(f"harnessdb://project/{project.project_id}/context-packets/")

    memory = _json_post(
        f"{base}/api/project/memories?project={project.project_id}",
        {"text": "Dashboard is served by the local daemon."},
    )
    assert memory["uri"] == f"harnessdb://project/{project.project_id}/memories/decisions"

    skill = _json_post(
        f"{base}/api/project/skills?project={project.project_id}",
        {"name": "debug", "body": "Inspect retrieval trajectories."},
    )
    assert skill["uri"] == f"harnessdb://project/{project.project_id}/skills/debug.md"

    memories = _json_get(f"{base}/api/project/memories?project={project.project_id}")
    assert memories[-1]["text"] == "Dashboard is served by the local daemon."

    tree = _json_get(f"{base}/api/project/tree?project={project.project_id}")
    assert any(item["type"] == "skill" for item in tree["entries"])


def _json_get(url: str):
    return json.loads(urllib.request.urlopen(url, timeout=5).read().decode())


def _json_post(url: str, payload: dict):
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    return json.loads(urllib.request.urlopen(request, timeout=5).read().decode())
