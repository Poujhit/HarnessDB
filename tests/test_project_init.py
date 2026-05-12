from __future__ import annotations

import json

from harnessdb.project import ProjectRegistry, init_project


def test_init_creates_project_storage_and_uri_roots(tmp_path, monkeypatch):
    home = tmp_path / "home"
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    monkeypatch.setenv("HARNESSDB_HOME", str(home))

    project = init_project(workspace)

    assert project.project_id
    assert project.workspace_path == str(workspace.resolve())
    assert (home / "projects" / project.project_id / "project.json").exists()
    assert project.uri_roots["resources"] == f"harnessdb://project/{project.project_id}/resources/"
    assert project.uri_roots["memories"] == f"harnessdb://project/{project.project_id}/memories/"
    assert project.uri_roots["skills"] == f"harnessdb://project/{project.project_id}/skills/"
    assert project.uri_roots["sessions"] == f"harnessdb://project/{project.project_id}/sessions/"
    assert project.uri_roots["context-packets"] == f"harnessdb://project/{project.project_id}/context-packets/"
    assert project.uri_roots["retrieval-trajectories"] == f"harnessdb://project/{project.project_id}/retrieval-trajectories/"
    assert project.uri_roots["agents"] == f"harnessdb://project/{project.project_id}/agents/"

    registry = ProjectRegistry()
    assert registry.resolve(workspace_path=str(workspace)).project_id == project.project_id


def test_init_writes_client_configs(tmp_path, monkeypatch):
    home = tmp_path / "home"
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    monkeypatch.setenv("HARNESSDB_HOME", str(home))
    monkeypatch.setattr("pathlib.Path.home", lambda: home)

    project = init_project(workspace, connect=["vscode", "codex", "copilot-cli"])

    vscode = json.loads((workspace / ".vscode" / "mcp.json").read_text())
    assert vscode["servers"]["harnessdb"]["command"] == "harnessdb"
    assert vscode["servers"]["harnessdb"]["args"] == ["mcp", "connect", "--project", project.project_id]

    codex = (workspace / ".codex" / "config.toml").read_text()
    assert "[mcp_servers.harnessdb]" in codex
    assert f'args = ["mcp", "connect", "--project", "{project.project_id}"]' in codex

    copilot = json.loads((home / ".copilot" / "mcp-config.json").read_text())
    assert copilot["servers"]["harnessdb"]["args"][-1] == project.project_id
