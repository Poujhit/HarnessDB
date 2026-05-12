# HarnessDB

HarnessDB is a local-first, project-scoped context database for coding agents.

It is designed around one rule: every resource, memory, session, context packet,
index item, and agent run belongs to exactly one project.

## Install For Development

```bash
pip install -e ".[test]"
```

## Initialize A Project

```bash
harnessdb init /path/to/project --connect vscode --connect codex
```

Initialization creates:

- a stable `project_id`
- local storage under `~/.harnessdb/projects/<project_id>/`
- project URI roots
- default ignore rules
- index state
- optional MCP client configuration

HarnessDB public URIs are always project-scoped:

```text
harnessdb://project/<project_id>/resources/...
harnessdb://project/<project_id>/memories/...
harnessdb://project/<project_id>/skills/...
harnessdb://project/<project_id>/sessions/...
harnessdb://project/<project_id>/context-packets/...
harnessdb://project/<project_id>/retrieval-trajectories/...
harnessdb://project/<project_id>/agents/<agent_id>/...
```

Unscoped global roots are not part of HarnessDB.

## Central Daemon

Run one local daemon:

```bash
harnessdb daemon start
harnessdb daemon status
```

The daemon owns the project registry, session management, memory, retrieval,
context packet creation, and the local MCP endpoint. It binds to `127.0.0.1`
and stores its local token in `~/.harnessdb/daemon.json`.

Each project also has a dashboard served by the daemon:

```text
http://127.0.0.1:<port>/dashboard?project=<project_id>
```

The dashboard shows project status, URI roots, sessions, memories, context
packets, file search, resource previews, skills, and retrieval trajectories. It
uses the same project-scoped daemon APIs as MCP, so separate projects remain
isolated.

## Context Features

HarnessDB keeps the filesystem management paradigm:

- `resources` mirror project files.
- `memories` store durable project decisions and session self-iteration records.
- `skills` store project-scoped agent instructions.
- `context-packets` store prepared context for agent tasks.
- `retrieval-trajectories` store observable directory traversal decisions.

Context packets include L0/L1/L2 layers:

- L0 abstract: tiny summary for broad routing.
- L1 overview: compact file signals and leading structure.
- L2 content: loaded on demand through resource reads or large context budgets.

Recursive retrieval walks project directories, scores path/content matches, and
writes a trajectory artifact so the dashboard can show why a file was selected.

Session end performs self-iteration by recording context references, durable
memory references, and long-term memory candidates under the project session
root.

Clients that only support command-based MCP use the stdio shim:

```bash
harnessdb mcp connect --project <project_id>
```

The shim connects to the already-running daemon. It does not start a second
HarnessDB service.

## Existing Agent Chat Clients

Existing chat surfaces connect to HarnessDB through MCP:

- VS Code Copilot via `.vscode/mcp.json`
- Codex CLI or Codex IDE via `.codex/config.toml`
- Copilot CLI via its MCP configuration

Those agents keep their own auth, model selection, subscriptions, and approval
flows. HarnessDB provides project tools and resources only.

## HarnessDB-Owned Agent Sessions

When HarnessDB starts an agent itself, it uses ACP with official local CLIs.
Launch specs are executable-plus-args arrays, not shell strings.

Examples:

```text
copilot ["--acp", "--stdio"]
gemini  ["--acp"]
```

Provider API keys and provider chat/VLM SDKs are intentionally not part of
HarnessDB core.
