from __future__ import annotations

from dataclasses import dataclass

SCHEME = "harnessdb://project/"
PROJECT_SECTIONS = (
    "resources",
    "memories",
    "skills",
    "sessions",
    "context-packets",
    "retrieval-trajectories",
    "agents",
)


class HarnessURIError(ValueError):
    pass


@dataclass(frozen=True)
class ParsedURI:
    project_id: str
    section: str
    path: str


def project_roots(project_id: str) -> dict[str, str]:
    return {
        section: f"{SCHEME}{project_id}/{section}/"
        for section in PROJECT_SECTIONS
    }


def parse_uri(uri: str) -> ParsedURI:
    if not uri.startswith(SCHEME):
        raise HarnessURIError("project required: URI must start with harnessdb://project/<project_id>/")
    rest = uri[len(SCHEME) :]
    parts = rest.split("/", 2)
    if len(parts) < 2 or not parts[0] or not parts[1]:
        raise HarnessURIError("project required: URI must include project_id and section")
    project_id = parts[0]
    section = parts[1]
    if section not in PROJECT_SECTIONS:
        allowed = ", ".join(PROJECT_SECTIONS)
        raise HarnessURIError(f"invalid project URI section '{section}', expected one of: {allowed}")
    path = parts[2] if len(parts) == 3 else ""
    return ParsedURI(project_id=project_id, section=section, path=path)


def require_project_uri(uri: str, project_id: str | None = None) -> ParsedURI:
    parsed = parse_uri(uri)
    if project_id is not None and parsed.project_id != project_id:
        raise HarnessURIError("project mismatch: URI belongs to a different project")
    return parsed
