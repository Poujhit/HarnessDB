from __future__ import annotations

import argparse
import json
import sys

from harnessdb.acp import ACPRuntime, DEFAULT_ACP_AGENTS
from harnessdb.client_config import write_client_configs
from harnessdb.daemon import daemon_status, restart_daemon, start_daemon, stop_daemon
from harnessdb.mcp import stdio_connect
from harnessdb.project import ProjectRegistry, init_project


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = args.func(args)
    except Exception as exc:  # noqa: BLE001
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if result is not None:
        print(json.dumps(result, indent=2, sort_keys=True))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="harnessdb")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="initialize a HarnessDB project")
    init.add_argument("workspace_path")
    init.add_argument(
        "--connect",
        action="append",
        default=[],
        help="write MCP client config: vscode, codex, copilot-cli, or all",
    )
    init.add_argument("--default-agent", default="default")
    init.set_defaults(func=cmd_init)

    daemon = sub.add_parser("daemon", help="manage the centralized local daemon")
    daemon_sub = daemon.add_subparsers(dest="daemon_command", required=True)
    daemon_start = daemon_sub.add_parser("start")
    daemon_start.add_argument("--foreground", action="store_true")
    daemon_start.add_argument("--port", type=int)
    daemon_start.set_defaults(func=cmd_daemon_start)
    daemon_sub.add_parser("stop").set_defaults(func=lambda args: stop_daemon())
    daemon_sub.add_parser("status").set_defaults(func=lambda args: daemon_status())
    daemon_restart = daemon_sub.add_parser("restart")
    daemon_restart.add_argument("--port", type=int)
    daemon_restart.set_defaults(func=cmd_daemon_restart)

    mcp = sub.add_parser("mcp", help="MCP helpers")
    mcp_sub = mcp.add_subparsers(dest="mcp_command", required=True)
    connect = mcp_sub.add_parser("connect", help="stdio MCP shim to the central daemon")
    connect.add_argument("--project", required=True)
    connect.set_defaults(func=cmd_mcp_connect)

    doctor = sub.add_parser("doctor", help="diagnose HarnessDB setup")
    doctor_sub = doctor.add_subparsers(dest="doctor_command", required=True)
    doctor_sub.add_parser("connections").set_defaults(func=cmd_doctor_connections)

    projects = sub.add_parser("projects", help="inspect projects")
    projects_sub = projects.add_subparsers(dest="projects_command", required=True)
    projects_sub.add_parser("list").set_defaults(func=cmd_projects_list)

    acp = sub.add_parser("acp", help="ACP runtime helpers")
    acp_sub = acp.add_subparsers(dest="acp_command", required=True)
    acp_run = acp_sub.add_parser("check-launch")
    acp_run.add_argument("--project", required=True)
    acp_run.add_argument("--agent", choices=sorted(DEFAULT_ACP_AGENTS), required=True)
    acp_run.set_defaults(func=cmd_acp_check_launch)

    return parser


def cmd_init(args: argparse.Namespace) -> dict:
    connect = _split_connect(args.connect)
    project = init_project(
        args.workspace_path,
        connect=connect,
        default_agent=args.default_agent,
    )
    status = daemon_status()
    dashboard_url = f"{status['dashboard_url']}?project={project.project_id}"
    return {
        "project_id": project.project_id,
        "workspace_path": project.workspace_path,
        "storage_path": project.storage_path,
        "uri_roots": project.uri_roots,
        "dashboard_url": dashboard_url,
    }


def cmd_daemon_start(args: argparse.Namespace) -> dict:
    return start_daemon(foreground=args.foreground, port=args.port)


def cmd_daemon_restart(args: argparse.Namespace) -> dict:
    return restart_daemon(port=args.port)


def cmd_mcp_connect(args: argparse.Namespace) -> None:
    raise SystemExit(stdio_connect(args.project))


def cmd_projects_list(args: argparse.Namespace) -> dict:
    del args
    return {"projects": [project.__dict__ for project in ProjectRegistry().list_projects()]}


def cmd_doctor_connections(args: argparse.Namespace) -> dict:
    del args
    registry = ProjectRegistry()
    status = daemon_status()
    projects = []
    for project in registry.list_projects():
        checks = {
            "project_id": project.project_id,
            "workspace_path": project.workspace_path,
            "storage_exists": project.storage_dir.exists(),
            "uri_roots": project.uri_roots,
            "dashboard_url": f"{status['dashboard_url']}?project={project.project_id}",
            "vscode_config": (project.workspace_dir / ".vscode" / "mcp.json").exists(),
            "codex_config": (project.workspace_dir / ".codex" / "config.toml").exists(),
        }
        projects.append(checks)
    return {"daemon": status, "projects": projects}


def cmd_acp_check_launch(args: argparse.Namespace) -> dict:
    project = ProjectRegistry().get(args.project)
    runtime = ACPRuntime(project)
    spec = DEFAULT_ACP_AGENTS[args.agent]
    runtime.assert_workspace_path(project.workspace_path)
    return {
        "project_id": project.project_id,
        "agent_id": spec.agent_id,
        "command": [spec.executable, *spec.args],
        "workspace_path": project.workspace_path,
        "shell": False,
    }


def _split_connect(values: list[str]) -> list[str]:
    result: list[str] = []
    for value in values:
        result.extend(part.strip() for part in value.split(",") if part.strip())
    return result


if __name__ == "__main__":
    raise SystemExit(main())
