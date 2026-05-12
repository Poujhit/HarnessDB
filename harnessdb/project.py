from __future__ import annotations

import hashlib
import re
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

from harnessdb.json_store import read_json, write_json
from harnessdb.paths import ensure_home, projects_home, registry_path
from harnessdb.uri import project_roots

DEFAULT_IGNORE_RULES = [
    ".git",
    ".harnessdb",
    ".venv",
    "__pycache__",
    "node_modules",
    "target",
    "dist",
    "build",
]


@dataclass(frozen=True)
class Project:
    project_id: str
    name: str
    workspace_path: str
    storage_path: str
    uri_roots: dict[str, str]
    created_at: float
    updated_at: float
    index_status: str
    ignore_rules: list[str]
    default_agent: str

    @property
    def storage_dir(self) -> Path:
        return Path(self.storage_path)

    @property
    def workspace_dir(self) -> Path:
        return Path(self.workspace_path)


class ProjectRegistry:
    def __init__(self, path: Path | None = None):
        ensure_home()
        self.path = path or registry_path()

    def _load(self) -> dict:
        return read_json(self.path, {"projects": {}, "workspace_index": {}})

    def _save(self, payload: dict) -> None:
        write_json(self.path, payload)

    def list_projects(self) -> list[Project]:
        payload = self._load()
        return [Project(**raw) for raw in payload.get("projects", {}).values()]

    def get(self, project_id: str) -> Project:
        payload = self._load()
        raw = payload.get("projects", {}).get(project_id)
        if raw is None:
            raise KeyError(f"unknown project_id: {project_id}")
        return Project(**raw)

    def resolve(self, *, project_id: str | None = None, workspace_path: str | None = None) -> Project:
        if project_id:
            return self.get(project_id)
        if not workspace_path:
            raise ValueError("project required: pass project_id or workspace_path")
        workspace = str(Path(workspace_path).expanduser().resolve())
        payload = self._load()
        resolved_project_id = payload.get("workspace_index", {}).get(workspace)
        if not resolved_project_id:
            raise ValueError(f"project required: no HarnessDB project initialized for {workspace}")
        return self.get(resolved_project_id)

    def upsert(self, project: Project) -> Project:
        payload = self._load()
        payload.setdefault("projects", {})[project.project_id] = asdict(project)
        payload.setdefault("workspace_index", {})[project.workspace_path] = project.project_id
        self._save(payload)
        return project


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", value.strip().lower()).strip("-")
    return slug or "project"


def stable_project_id(workspace: Path) -> str:
    digest = hashlib.sha256(str(workspace).encode("utf-8")).hexdigest()[:12]
    return f"{slugify(workspace.name)}-{digest}"


def create_project_dirs(project: Project) -> None:
    storage = project.storage_dir
    for relative in [
        "",
        "resources",
        "memories",
        "skills",
        "sessions",
        "context-packets",
        "retrieval-trajectories",
        "agents",
        "index",
        "logs",
    ]:
        (storage / relative).mkdir(parents=True, exist_ok=True)
    write_json(storage / "project.json", asdict(project))
    write_json(storage / "index" / "state.json", {"status": project.index_status, "updated_at": project.updated_at})
    write_json(storage / "ignore.json", {"rules": project.ignore_rules})


def init_project(
    workspace_path: str | Path,
    *,
    connect: Iterable[str] = (),
    default_agent: str = "default",
    registry: ProjectRegistry | None = None,
) -> Project:
    workspace = Path(workspace_path).expanduser().resolve()
    if not workspace.exists():
        raise FileNotFoundError(f"workspace_path does not exist: {workspace}")
    if not workspace.is_dir():
        raise NotADirectoryError(f"workspace_path is not a directory: {workspace}")

    registry = registry or ProjectRegistry()
    now = time.time()
    project_id = stable_project_id(workspace)
    storage = (projects_home() / project_id).resolve()
    existing = None
    try:
        existing = registry.get(project_id)
    except KeyError:
        pass

    project = Project(
        project_id=project_id,
        name=workspace.name,
        workspace_path=str(workspace),
        storage_path=str(storage),
        uri_roots=project_roots(project_id),
        created_at=existing.created_at if existing else now,
        updated_at=now,
        index_status="initialized",
        ignore_rules=list(DEFAULT_IGNORE_RULES),
        default_agent=default_agent,
    )
    create_project_dirs(project)
    registry.upsert(project)

    if connect:
        from harnessdb.client_config import write_client_configs

        write_client_configs(project, connect)

    return project
