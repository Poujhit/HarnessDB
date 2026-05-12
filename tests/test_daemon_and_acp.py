from __future__ import annotations

from harnessdb.acp import ACPRuntime, DEFAULT_ACP_AGENTS
from harnessdb.daemon_config import load_daemon_config
from harnessdb.project import init_project


def test_daemon_config_is_local_and_tokenized(tmp_path, monkeypatch):
    monkeypatch.setenv("HARNESSDB_HOME", str(tmp_path / "home"))

    config = load_daemon_config()

    assert config["host"] == "127.0.0.1"
    assert isinstance(config["port"], int)
    assert config["token"]


def test_acp_specs_are_argument_arrays_and_workspace_scoped(tmp_path, monkeypatch):
    monkeypatch.setenv("HARNESSDB_HOME", str(tmp_path / "home"))
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    project = init_project(workspace)
    runtime = ACPRuntime(project)

    spec = DEFAULT_ACP_AGENTS["copilot"]

    assert spec.executable == "copilot"
    assert spec.args == ["--acp", "--stdio"]
    assert runtime.assert_workspace_path(workspace / "file.txt") == (workspace / "file.txt").resolve()

    outside = tmp_path / "outside.txt"
    try:
        runtime.assert_workspace_path(outside)
    except PermissionError as exc:
        assert "escapes project workspace" in str(exc)
    else:
        raise AssertionError("expected workspace escape to fail")
