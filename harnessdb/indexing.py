from __future__ import annotations

import fnmatch
from pathlib import Path

from harnessdb.project import Project


def should_ignore(path: Path, project: Project) -> bool:
    relative_parts = path.relative_to(project.workspace_dir).parts
    for part in relative_parts:
        for rule in project.ignore_rules:
            if part == rule or fnmatch.fnmatch(part, rule):
                return True
    return False


def iter_project_files(project: Project, *, limit: int = 500) -> list[Path]:
    files: list[Path] = []
    root = project.workspace_dir
    for path in root.rglob("*"):
        if len(files) >= limit:
            break
        if path.is_dir():
            continue
        try:
            if should_ignore(path, project):
                continue
        except ValueError:
            continue
        files.append(path)
    return files


def project_file_uri(project: Project, path: Path) -> str:
    relative = path.relative_to(project.workspace_dir).as_posix()
    return f"harnessdb://project/{project.project_id}/resources/{relative}"


def resolve_resource_uri(project: Project, uri: str) -> Path:
    from harnessdb.uri import require_project_uri

    parsed = require_project_uri(uri, project.project_id)
    if parsed.section != "resources":
        raise ValueError("URI is not a project resource")
    target = (project.workspace_dir / parsed.path).resolve()
    workspace = project.workspace_dir.resolve()
    if target != workspace and workspace not in target.parents:
        raise PermissionError("resource path escapes project workspace")
    if should_ignore(target, project):
        raise PermissionError("resource path is ignored by project policy")
    return target
