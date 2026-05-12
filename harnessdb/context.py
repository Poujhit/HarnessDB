from __future__ import annotations

import time
from dataclasses import asdict

from harnessdb.indexing import iter_project_files, project_file_uri, resolve_resource_uri
from harnessdb.json_store import append_jsonl, read_jsonl, write_json
from harnessdb.layers import context_layers_for_file
from harnessdb.project import Project
from harnessdb.retrieval import recursive_retrieve
from harnessdb.sessions import SessionStore


def remember_decision(project: Project, text: str, *, session_id: str | None = None) -> dict:
    if not text.strip():
        raise ValueError("decision text is required")
    row = {
        "project_id": project.project_id,
        "session_id": session_id,
        "text": text.strip(),
        "created_at": time.time(),
        "uri": f"harnessdb://project/{project.project_id}/memories/decisions",
    }
    append_jsonl(project.storage_dir / "memories" / "decisions.jsonl", row)
    if session_id:
        record_session_event(project, session_id, "memory", row)
    return row


def list_memories(project: Project) -> list[dict]:
    return read_jsonl(project.storage_dir / "memories" / "decisions.jsonl")


def search_project(project: Project, query: str, *, limit: int = 20) -> list[dict]:
    retrieval = recursive_retrieve(project, query, limit=limit)
    return retrieval["matches"]


def read_resource(project: Project, uri: str, *, max_bytes: int = 64_000) -> dict:
    path = resolve_resource_uri(project, uri)
    if not path.exists():
        raise FileNotFoundError(uri)
    if not path.is_file():
        raise IsADirectoryError(uri)
    content = path.read_bytes()[:max_bytes].decode("utf-8", errors="replace")
    return {
        "uri": uri,
        "path": path.relative_to(project.workspace_dir).as_posix(),
        "content": content,
        "layers": context_layers_for_file(project, path, include_l2=True),
    }


def prepare_context(
    project: Project,
    task: str,
    *,
    budget: int = 16_000,
    session_id: str | None = None,
    agent_id: str = "default",
) -> dict:
    if not task.strip():
        raise ValueError("task is required")
    session = SessionStore(project).active_or_create(session_id=session_id, agent_id=agent_id)
    retrieval = recursive_retrieve(project, task, limit=20)
    matches: list[dict] = retrieval["matches"]

    if not matches:
        matches = [
            {"uri": project_file_uri(project, path), "path": path.relative_to(project.workspace_dir).as_posix(), "snippet": ""}
            for path in iter_project_files(project, limit=10)
        ]

    memories = list_memories(project)[-10:]
    layers = []
    include_l2 = budget >= 32_000
    for match in matches[:8]:
        try:
            layers.append(
                context_layers_for_file(project, project.workspace_dir / match["path"], include_l2=include_l2)
            )
        except OSError:
            continue
    packet = {
        "project_id": project.project_id,
        "session_id": session.session_id,
        "agent_id": agent_id,
        "task": task,
        "budget": budget,
        "created_at": time.time(),
        "uri": f"harnessdb://project/{project.project_id}/context-packets/{session.session_id}-{int(time.time())}.json",
        "summary": f"Project context for {project.name}: {task}",
        "relevant_files": matches[:20],
        "context_layers": layers,
        "retrieval_trajectory": {
            "uri": retrieval["uri"],
            "target_path": retrieval["target_path"],
            "visited": retrieval["trajectory"],
        },
        "decisions": memories,
        "commands": [],
        "risks": [],
        "open_questions": [],
        "sessions": [asdict(session)],
    }
    packet_name = packet["uri"].rsplit("/", 1)[-1]
    write_json(project.storage_dir / "context-packets" / packet_name, packet)
    record_session_event(project, session.session_id, "context_packet", {"uri": packet["uri"], "task": task})
    return packet


def summarize_session(project: Project, session_id: str, summary: str) -> dict:
    SessionStore(project).get(session_id)
    row = {
        "project_id": project.project_id,
        "session_id": session_id,
        "summary": summary.strip(),
        "created_at": time.time(),
        "uri": f"harnessdb://project/{project.project_id}/sessions/{session_id}/summary",
    }
    append_jsonl(project.storage_dir / "sessions" / "summaries.jsonl", row)
    record_session_event(project, session_id, "summary", row)
    return row


def record_session_event(project: Project, session_id: str, kind: str, payload: dict) -> dict:
    event = {
        "project_id": project.project_id,
        "session_id": session_id,
        "kind": kind,
        "payload": payload,
        "created_at": time.time(),
    }
    append_jsonl(project.storage_dir / "sessions" / "events.jsonl", event)
    return event


def auto_iterate_session(project: Project, session_id: str) -> dict:
    SessionStore(project).get(session_id)
    events = [
        event
        for event in read_jsonl(project.storage_dir / "sessions" / "events.jsonl")
        if event.get("session_id") == session_id
    ]
    context_refs = [
        event.get("payload", {}).get("uri")
        for event in events
        if event.get("kind") in {"context_packet", "resource"} and event.get("payload", {}).get("uri")
    ]
    memory_refs = [
        event.get("payload", {}).get("uri")
        for event in events
        if event.get("kind") == "memory" and event.get("payload", {}).get("uri")
    ]
    summary = {
        "project_id": project.project_id,
        "session_id": session_id,
        "created_at": time.time(),
        "event_count": len(events),
        "context_references": context_refs,
        "memory_references": memory_refs,
        "long_term_memory_candidates": [
            event.get("payload", {}).get("text")
            for event in events
            if event.get("kind") == "memory" and event.get("payload", {}).get("text")
        ],
        "uri": f"harnessdb://project/{project.project_id}/sessions/{session_id}/self-iteration",
    }
    write_json(project.storage_dir / "sessions" / f"{session_id}-self-iteration.json", summary)
    append_jsonl(project.storage_dir / "memories" / "session-iterations.jsonl", summary)
    return summary


def project_status(project: Project) -> dict:
    sessions = SessionStore(project).list()
    files = iter_project_files(project, limit=10_000)
    return {
        "project_id": project.project_id,
        "name": project.name,
        "workspace_path": project.workspace_path,
        "storage_path": project.storage_path,
        "uri_roots": project.uri_roots,
        "index_status": project.index_status,
        "file_count_sample": len(files),
        "session_count": len(sessions),
        "memory_count": len(list_memories(project)),
        "skill_count": len(list((project.storage_dir / "skills").glob("*.md"))),
        "trajectory_count": len(list((project.storage_dir / "retrieval-trajectories").glob("*.json"))),
    }
