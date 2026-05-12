from __future__ import annotations

import time
from pathlib import Path

from harnessdb.indexing import iter_project_files, project_file_uri
from harnessdb.json_store import write_json
from harnessdb.project import Project


def recursive_retrieve(
    project: Project,
    query: str,
    *,
    target_path: str | None = None,
    limit: int = 20,
) -> dict:
    query_terms = [part.lower() for part in query.replace("/", " ").split() if part.strip()]
    root = _target_root(project, target_path)
    trajectory: list[dict] = []
    matches: list[dict] = []

    for directory, dirs, files in _walk(root, project.workspace_dir):
        relative_dir = directory.relative_to(project.workspace_dir).as_posix()
        if relative_dir == ".":
            relative_dir = ""
        dir_score = _score(relative_dir, query_terms)
        trajectory.append(
            {
                "type": "directory",
                "path": relative_dir or ".",
                "score": dir_score,
                "reason": "path match" if dir_score else "recursive scan",
                "children": len(dirs) + len(files),
            }
        )
        for file_name in files:
            path = directory / file_name
            text = _read_text(path)
            relative = path.relative_to(project.workspace_dir).as_posix()
            score = _score(relative, query_terms) + _score(text, query_terms)
            if score <= 0 and query_terms:
                continue
            snippet = _snippet(text, query_terms)
            matches.append(
                {
                    "uri": project_file_uri(project, path),
                    "path": relative,
                    "score": score,
                    "snippet": snippet,
                }
            )
            trajectory.append(
                {
                    "type": "file",
                    "path": relative,
                    "score": score,
                    "reason": "content/path match" if score else "fallback candidate",
                }
            )

    matches.sort(key=lambda item: (-item["score"], item["path"]))
    if not query_terms and not matches:
        matches = [
            {
                "uri": project_file_uri(project, path),
                "path": path.relative_to(project.workspace_dir).as_posix(),
                "score": 0,
                "snippet": "",
            }
            for path in iter_project_files(project, limit=limit)
        ]
    result = {
        "project_id": project.project_id,
        "query": query,
        "target_path": target_path or ".",
        "created_at": time.time(),
        "matches": matches[:limit],
        "trajectory": trajectory,
    }
    name = f"{int(result['created_at'])}-{abs(hash((project.project_id, query))) % 100000}.json"
    uri = f"harnessdb://project/{project.project_id}/retrieval-trajectories/{name}"
    result["uri"] = uri
    write_json(project.storage_dir / "retrieval-trajectories" / name, result)
    return result


def _target_root(project: Project, target_path: str | None) -> Path:
    if not target_path:
        return project.workspace_dir
    root = (project.workspace_dir / target_path).resolve()
    workspace = project.workspace_dir.resolve()
    if root != workspace and workspace not in root.parents:
        raise PermissionError("retrieval target escapes project workspace")
    return root


def _walk(root: Path, workspace: Path):
    for directory in [root, *[path for path in root.rglob("*") if path.is_dir()]]:
        try:
            rel_parts = directory.relative_to(workspace).parts
        except ValueError:
            continue
        if any(part in {".git", ".harnessdb", "node_modules", "__pycache__", "target"} for part in rel_parts):
            continue
        dirs: list[str] = []
        files: list[str] = []
        for child in sorted(directory.iterdir(), key=lambda item: item.name):
            if child.name in {".git", ".harnessdb", "node_modules", "__pycache__", "target"}:
                continue
            if child.is_dir():
                dirs.append(child.name)
            elif child.is_file():
                files.append(child.name)
        yield directory, dirs, files


def _score(text: str, terms: list[str]) -> int:
    lower = text.lower()
    return sum(lower.count(term) for term in terms)


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _snippet(text: str, terms: list[str]) -> str:
    lower = text.lower()
    for term in terms:
        index = lower.find(term)
        if index >= 0:
            start = max(0, index - 80)
            end = min(len(text), index + len(term) + 120)
            return text[start:end].replace("\n", " ")
    return text[:180].replace("\n", " ")
