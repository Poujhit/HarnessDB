from __future__ import annotations

from pathlib import Path

from harnessdb.indexing import iter_project_files, project_file_uri
from harnessdb.json_store import read_jsonl
from harnessdb.project import Project


def project_tree(project: Project, *, max_entries: int = 200) -> dict:
    entries: list[dict] = []
    for path in iter_project_files(project, limit=max_entries):
        entries.append(
            {
                "type": "resource",
                "path": path.relative_to(project.workspace_dir).as_posix(),
                "uri": project_file_uri(project, path),
            }
        )
    for memory in read_jsonl(project.storage_dir / "memories" / "decisions.jsonl"):
        entries.append({"type": "memory", "path": "decisions", "uri": memory["uri"]})
    for skill in sorted((project.storage_dir / "skills").glob("*.md")):
        entries.append(
            {
                "type": "skill",
                "path": skill.name,
                "uri": f"harnessdb://project/{project.project_id}/skills/{skill.name}",
            }
        )
    return {"project_id": project.project_id, "roots": project.uri_roots, "entries": entries}


def add_skill(project: Project, name: str, body: str) -> dict:
    safe_name = "".join(ch if ch.isalnum() or ch in {"-", "_"} else "-" for ch in name).strip("-")
    if not safe_name:
        raise ValueError("skill name is required")
    path = project.storage_dir / "skills" / f"{safe_name}.md"
    path.write_text(body.strip() + "\n", encoding="utf-8")
    return {
        "project_id": project.project_id,
        "name": safe_name,
        "path": str(path),
        "uri": f"harnessdb://project/{project.project_id}/skills/{path.name}",
    }


def read_skill(project: Project, name: str) -> dict:
    path = project.storage_dir / "skills" / Path(name).name
    if path.suffix != ".md":
        path = path.with_suffix(".md")
    if not path.exists():
        raise FileNotFoundError(name)
    return {
        "project_id": project.project_id,
        "name": path.stem,
        "uri": f"harnessdb://project/{project.project_id}/skills/{path.name}",
        "content": path.read_text(encoding="utf-8"),
    }
