from __future__ import annotations

import secrets
import socket

from harnessdb.json_store import read_json, write_json
from harnessdb.paths import daemon_config_path, ensure_home

DEFAULT_HOST = "127.0.0.1"


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind((DEFAULT_HOST, 0))
        return int(sock.getsockname()[1])


def load_daemon_config() -> dict:
    ensure_home()
    path = daemon_config_path()
    config = read_json(path, {})
    if not config:
        config = {
            "host": DEFAULT_HOST,
            "port": find_free_port(),
            "token": secrets.token_urlsafe(32),
            "pid": None,
        }
        write_json(path, config)
    return config


def save_daemon_config(config: dict) -> None:
    ensure_home()
    write_json(daemon_config_path(), config)
