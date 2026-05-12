from __future__ import annotations

import json

from harnessdb.mcp import handle_jsonrpc
from harnessdb.project import init_project


def call(project_id: str, name: str, arguments: dict):
    response = handle_jsonrpc(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        },
        project_id=project_id,
    )
    assert "error" not in response
    text = response["result"]["content"][0]["text"]
    return json.loads(text)


def test_mcp_lists_tools_and_prepares_project_context(tmp_path, monkeypatch):
    monkeypatch.setenv("HARNESSDB_HOME", str(tmp_path / "home"))
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    (workspace / "app.py").write_text("def run():\n    return 'context packet'\n")
    project = init_project(workspace)

    tools = handle_jsonrpc({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}, project_id=project.project_id)
    names = {tool["name"] for tool in tools["result"]["tools"]}
    assert {
        "prepare_context",
        "remember_decision",
        "search_project",
        "recursive_retrieve",
        "project_tree",
        "add_skill",
        "read_resource",
    } <= names

    packet = call(project.project_id, "prepare_context", {"task": "change context packet handling"})
    assert packet["project_id"] == project.project_id
    assert packet["uri"].startswith(f"harnessdb://project/{project.project_id}/context-packets/")
    assert all(item["uri"].startswith(f"harnessdb://project/{project.project_id}/resources/") for item in packet["relevant_files"])
    assert packet["context_layers"][0]["l0"]["kind"] == "abstract"
    assert packet["context_layers"][0]["l1"]["kind"] == "overview"
    assert packet["context_layers"][0]["l2"]["loaded"] is False
    assert packet["retrieval_trajectory"]["uri"].startswith(
        f"harnessdb://project/{project.project_id}/retrieval-trajectories/"
    )

    skill = call(project.project_id, "add_skill", {"name": "review", "body": "Review code carefully."})
    assert skill["uri"] == f"harnessdb://project/{project.project_id}/skills/review.md"
    tree = call(project.project_id, "project_tree", {})
    assert any(item["type"] == "skill" for item in tree["entries"])

    ended = call(project.project_id, "end_session", {"session_id": packet["session_id"]})
    assert ended["self_iteration"]["uri"].endswith(f"/sessions/{packet['session_id']}/self-iteration")


def test_mcp_project_isolation(tmp_path, monkeypatch):
    monkeypatch.setenv("HARNESSDB_HOME", str(tmp_path / "home"))
    one = tmp_path / "one"
    two = tmp_path / "two"
    one.mkdir()
    two.mkdir()
    (one / "only_one.txt").write_text("alpha")
    (two / "only_two.txt").write_text("beta")
    project_one = init_project(one)
    project_two = init_project(two)

    result = call(project_one.project_id, "search_project", {"query": "only_two"})
    assert result == []

    result_two = call(project_two.project_id, "search_project", {"query": "only_two"})
    assert result_two[0]["uri"].startswith(f"harnessdb://project/{project_two.project_id}/resources/")
