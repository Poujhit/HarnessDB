from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path

from harnessdb.project import Project


@dataclass(frozen=True)
class ACPAgentSpec:
    agent_id: str
    executable: str
    args: list[str]


DEFAULT_ACP_AGENTS = {
    "copilot": ACPAgentSpec("copilot", "copilot", ["--acp", "--stdio"]),
    "gemini": ACPAgentSpec("gemini", "gemini", ["--acp"]),
}


class ACPRuntime:
    def __init__(self, project: Project):
        self.project = project

    def launch(self, spec: ACPAgentSpec) -> subprocess.Popen:
        workspace = Path(self.project.workspace_path).resolve()
        return subprocess.Popen(
            [spec.executable, *spec.args],
            cwd=str(workspace),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            shell=False,
        )

    def assert_workspace_path(self, path: str | Path) -> Path:
        workspace = Path(self.project.workspace_path).resolve()
        target = Path(path).expanduser().resolve()
        if target != workspace and workspace not in target.parents:
            raise PermissionError("ACP file or terminal action escapes project workspace")
        return target
