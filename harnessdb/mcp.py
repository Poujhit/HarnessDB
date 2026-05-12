from __future__ import annotations

import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from harnessdb.context import (
    auto_iterate_session,
    list_memories,
    prepare_context,
    project_status,
    read_resource,
    remember_decision,
    search_project,
    summarize_session,
)
from harnessdb.daemon_config import load_daemon_config
from harnessdb.filesystem import add_skill, project_tree, read_skill
from harnessdb.project import ProjectRegistry
from harnessdb.retrieval import recursive_retrieve
from harnessdb.sessions import SessionStore

TOOLS = [
    {
        "name": "start_session",
        "description": "Start a HarnessDB project session for this MCP client.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "resume_session",
        "description": "Resume a HarnessDB project session by session_id.",
        "inputSchema": {"type": "object", "properties": {"session_id": {"type": "string"}}},
    },
    {
        "name": "prepare_context",
        "description": "Build a project-scoped context packet for a task.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "task": {"type": "string"},
                "budget": {"type": "integer"},
                "session_id": {"type": "string"},
                "agent_id": {"type": "string"},
            },
            "required": ["task"],
        },
    },
    {
        "name": "search_project",
        "description": "Search indexed project paths and text.",
        "inputSchema": {"type": "object", "properties": {"query": {"type": "string"}}},
    },
    {
        "name": "recursive_retrieve",
        "description": "Run directory recursive retrieval and return the trajectory.",
        "inputSchema": {"type": "object", "properties": {"query": {"type": "string"}}},
    },
    {
        "name": "read_resource",
        "description": "Read a project resource URI.",
        "inputSchema": {"type": "object", "properties": {"uri": {"type": "string"}}},
    },
    {
        "name": "project_tree",
        "description": "List project filesystem-style resources, memories, and skills.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "add_skill",
        "description": "Store a project-scoped skill.",
        "inputSchema": {
            "type": "object",
            "properties": {"name": {"type": "string"}, "body": {"type": "string"}},
            "required": ["name", "body"],
        },
    },
    {
        "name": "read_skill",
        "description": "Read a project-scoped skill.",
        "inputSchema": {"type": "object", "properties": {"name": {"type": "string"}}},
    },
    {
        "name": "remember_decision",
        "description": "Store a durable project decision.",
        "inputSchema": {"type": "object", "properties": {"text": {"type": "string"}}},
    },
    {
        "name": "list_memories",
        "description": "List durable project memories.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "summarize_session",
        "description": "Store a user or agent supplied summary for a session.",
        "inputSchema": {
            "type": "object",
            "properties": {"session_id": {"type": "string"}, "summary": {"type": "string"}},
            "required": ["session_id", "summary"],
        },
    },
    {
        "name": "project_status",
        "description": "Return HarnessDB project status.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "end_session",
        "description": "End a HarnessDB project session.",
        "inputSchema": {"type": "object", "properties": {"session_id": {"type": "string"}}},
    },
]

PROMPTS = [
    {
        "name": "use-harnessdb-project-context",
        "description": "Use HarnessDB context before making project changes.",
        "arguments": [],
    },
    {
        "name": "save-durable-project-decisions",
        "description": "Store durable decisions in HarnessDB when they are made.",
        "arguments": [],
    },
]


def handle_jsonrpc(payload: dict[str, Any], *, project_id: str | None) -> dict[str, Any]:
    request_id = payload.get("id")
    method = payload.get("method")
    params = payload.get("params") or {}
    try:
        if method == "initialize":
            result = {
                "protocolVersion": "2025-06-18",
                "serverInfo": {"name": "harnessdb", "version": "0.1.0"},
                "capabilities": {"tools": {}, "resources": {}, "prompts": {}},
            }
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "resources/list":
            project = _project(project_id)
            result = {
                "resources": [
                    {"uri": uri, "name": name, "mimeType": "application/json"}
                    for name, uri in project.uri_roots.items()
                ]
            }
        elif method == "prompts/list":
            result = {"prompts": PROMPTS}
        elif method == "prompts/get":
            result = _prompt_result(params.get("name"))
        elif method == "tools/call":
            result = _call_tool(project_id, params.get("name"), params.get("arguments") or {})
        else:
            raise ValueError(f"unsupported MCP method: {method}")
        return {"jsonrpc": "2.0", "id": request_id, "result": result}
    except Exception as exc:  # noqa: BLE001
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {"code": -32000, "message": str(exc)},
        }


def _project(project_id: str | None):
    if not project_id:
        raise ValueError("project required")
    return ProjectRegistry().get(project_id)


def _tool_result(payload: Any) -> dict[str, Any]:
    text = json.dumps(payload, indent=2, sort_keys=True)
    return {"content": [{"type": "text", "text": text}]}


def _call_tool(project_id: str | None, name: str | None, args: dict[str, Any]) -> dict[str, Any]:
    project = _project(project_id)
    store = SessionStore(project)
    if name == "start_session":
        return _tool_result(
            store.start(
                client_kind=args.get("client_kind", "mcp"),
                client_instance_id=args.get("client_instance_id", "default"),
                agent_id=args.get("agent_id", "default"),
                label=args.get("label", ""),
            ).__dict__
        )
    if name == "resume_session":
        return _tool_result(store.get(args["session_id"]).__dict__)
    if name == "prepare_context":
        return _tool_result(
            prepare_context(
                project,
                args["task"],
                budget=int(args.get("budget", 16_000)),
                session_id=args.get("session_id"),
                agent_id=args.get("agent_id", "default"),
            )
        )
    if name == "search_project":
        return _tool_result(search_project(project, args["query"], limit=int(args.get("limit", 20))))
    if name == "recursive_retrieve":
        return _tool_result(recursive_retrieve(project, args["query"], limit=int(args.get("limit", 20))))
    if name == "read_resource":
        return _tool_result(read_resource(project, args["uri"]))
    if name == "project_tree":
        return _tool_result(project_tree(project, max_entries=int(args.get("max_entries", 200))))
    if name == "add_skill":
        return _tool_result(add_skill(project, args["name"], args["body"]))
    if name == "read_skill":
        return _tool_result(read_skill(project, args["name"]))
    if name == "remember_decision":
        return _tool_result(remember_decision(project, args["text"], session_id=args.get("session_id")))
    if name == "list_memories":
        return _tool_result(list_memories(project))
    if name == "summarize_session":
        return _tool_result(summarize_session(project, args["session_id"], args["summary"]))
    if name == "project_status":
        return _tool_result(project_status(project))
    if name == "end_session":
        session = store.end(args["session_id"])
        return _tool_result({"session": session.__dict__, "self_iteration": auto_iterate_session(project, session.session_id)})
    raise ValueError(f"unknown HarnessDB tool: {name}")


def _prompt_result(name: str | None) -> dict[str, Any]:
    if name == "use-harnessdb-project-context":
        text = (
            "Before answering or changing files, call HarnessDB prepare_context for the current "
            "task. Use harnessdb://project/... URI references in your reasoning and cite important "
            "project decisions from HarnessDB memory."
        )
    elif name == "save-durable-project-decisions":
        text = (
            "When a durable implementation, architecture, or workflow decision is made, call "
            "HarnessDB remember_decision with a concise statement."
        )
    else:
        raise ValueError(f"unknown prompt: {name}")
    return {"description": name, "messages": [{"role": "user", "content": {"type": "text", "text": text}}]}


def stdio_connect(project_id: str) -> int:
    config = load_daemon_config()
    url = f"http://{config['host']}:{config['port']}/mcp?project={urllib.parse.quote(project_id)}"
    token = config["token"]
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            payload = json.loads(line)
            response = _post_json(url, token, payload)
        except Exception as exc:  # noqa: BLE001
            response = {"jsonrpc": "2.0", "id": None, "error": {"code": -32000, "message": str(exc)}}
        sys.stdout.write(json.dumps(response, separators=(",", ":")) + "\n")
        sys.stdout.flush()
    return 0


def _post_json(url: str, token: str, payload: dict[str, Any]) -> dict[str, Any]:
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"daemon MCP request failed: HTTP {exc.code}: {detail}") from exc
