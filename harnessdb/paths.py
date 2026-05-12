from __future__ import annotations

import os
from pathlib import Path

HARNESSDB_HOME_ENV = "HARNESSDB_HOME"


def harnessdb_home() -> Path:
    configured = os.environ.get(HARNESSDB_HOME_ENV)
    if configured:
        return Path(configured).expanduser().resolve()
    return (Path.home() / ".harnessdb").resolve()


def projects_home() -> Path:
    return harnessdb_home() / "projects"


def registry_path() -> Path:
    return harnessdb_home() / "registry.json"


def daemon_config_path() -> Path:
    return harnessdb_home() / "daemon.json"


def ensure_home() -> Path:
    home = harnessdb_home()
    home.mkdir(parents=True, exist_ok=True)
    projects_home().mkdir(parents=True, exist_ok=True)
    return home
