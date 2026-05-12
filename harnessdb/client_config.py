from __future__ import annotations

import json
from pathlib import Path

from harnessdb.json_store import read_json, write_json
from harnessdb.project import Project


def stdio_server_config(project: Project) -> dict:
    return {
        "type": "stdio",
        "command": "harnessdb",
        "args": ["mcp", "connect", "--project", project.project_id],
    }


def write_client_configs(project: Project, clients: list[str] | tuple[str, ...] | set[str]) -> list[Path]:
    written: list[Path] = []
    normalized = {client.strip().lower() for client in clients}
    if "all" in normalized:
        normalized.update({"vscode", "codex", "copilot-cli"})

    if "vscode" in normalized:
        written.append(write_vscode_config(project))
    if "codex" in normalized:
        written.append(write_codex_config(project))
    if "copilot-cli" in normalized or "copilot" in normalized:
        written.append(write_copilot_cli_config(project))

    unknown = normalized - {"all", "vscode", "codex", "copilot", "copilot-cli"}
    if unknown:
        raise ValueError(f"unknown client connection target(s): {', '.join(sorted(unknown))}")
    return written


def write_vscode_config(project: Project) -> Path:
    path = project.workspace_dir / ".vscode" / "mcp.json"
    payload = read_json(path, {"servers": {}})
    payload.setdefault("servers", {})["harnessdb"] = stdio_server_config(project)
    write_json(path, payload)
    return path


def write_codex_config(project: Project) -> Path:
    path = project.workspace_dir / ".codex" / "config.toml"
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    cleaned = _remove_toml_section(existing, "mcp_servers.harnessdb").rstrip()
    section = "\n".join(
        [
            "[mcp_servers.harnessdb]",
            'command = "harnessdb"',
            f'args = ["mcp", "connect", "--project", "{project.project_id}"]',
            "",
        ]
    )
    content = f"{cleaned}\n\n{section}" if cleaned else section
    path.write_text(content, encoding="utf-8")
    return path


def write_copilot_cli_config(project: Project) -> Path:
    path = Path.home() / ".copilot" / "mcp-config.json"
    payload = read_json(path, {"servers": {}})
    payload.setdefault("servers", {})["harnessdb"] = stdio_server_config(project)
    write_json(path, payload)
    return path


def _remove_toml_section(content: str, section_name: str) -> str:
    lines = content.splitlines()
    output: list[str] = []
    in_target = False
    target_header = f"[{section_name}]"
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            in_target = stripped == target_header
            if in_target:
                continue
        if not in_target:
            output.append(line)
    return "\n".join(output)


def dump_config_summary(path: Path) -> str:
    if path.suffix == ".json":
        return json.dumps(read_json(path, {}), indent=2, sort_keys=True)
    return path.read_text(encoding="utf-8")
