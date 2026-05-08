#!/usr/bin/env python3
"""Simple test for opencode-ai SDK"""

import json
import os
import subprocess
import sys
import time
import traceback

from opencode_ai import Opencode


def execute_cmd(cmd):
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            text=True,
            encoding="utf-8",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True,
        )
        stdout = result.stdout.strip()
        return stdout
    except subprocess.CalledProcessError as e:
        print(f"{e}")
        return None
    except Exception as e:
        print(f"{str(e)}")
        return None


def start_opencode():
    """opencode serve"""
    pid = None
    try:
        if sys.platform == "win32":
            creationflags = subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS
            proc = subprocess.Popen(
                ["opencode", "serve"],
                shell=False,
                creationflags=creationflags,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
            )
            pid = proc.pid
        else:
            cmd = ["opencode", "serve"]
            with open("opencode.log", "a", encoding="utf-8") as log_file:
                proc = subprocess.Popen(
                    cmd,
                    preexec_fn=os.setsid,
                    stdout=log_file,
                    stderr=subprocess.STDOUT,
                    stdin=subprocess.DEVNULL,
                )
                pid = proc.pid

        print(f"opencode servePID: {pid}")
        time.sleep(2)
        return pid
    except Exception as e:
        print(f"opencode: {e}")
        traceback.print_exc()
        return None


def check_serve_status():
    """opencode"""
    try:
        client = Opencode(base_url="http://127.0.0.1:4096")
        client.app.modes()
    except Exception as e:
        print(f"opencode: {e}")
        pid = start_opencode()
        if pid:
            time.sleep(3)


def read_new_messages(client, session_id, last_ts):
    """
     client.session.messages
    """
    messages = client.session.messages(id=session_id, extra_query={"limit": 10})
    next_ts = last_ts
    new_messages = []
    has_finished = False

    for message in messages:
        created_time = 0
        if hasattr(message, "info") and message.info:
            if hasattr(message.info, "time") and message.info.time:
                if hasattr(message.info.time, "created"):
                    created_time = message.info.time.created

        if created_time > last_ts:
            new_messages.append(message)
            if created_time > next_ts:
                next_ts = created_time

    if messages:
        last_message = messages[-1]
        if last_message.parts:
            for part in last_message.parts:
                if hasattr(part, "type") and part.type == "step-finish":
                    has_finished = True

    status = "finished" if has_finished else "running"
    return status, new_messages, next_ts


file_path = "status.json"


def read_status():
    if not os.path.exists(file_path):
        return {}
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data
    except Exception as e:
        print(f" {file_path} {e}")
        return {}


def write_status(status):
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(json.dumps(status))
    except Exception as e:
        print(f" {file_path} {e}")


def list_project(client):
    import httpx

    http_client = httpx.Client(base_url="http://127.0.0.1:4096")
    response = http_client.get("/project")
    projects = response.json()
    project_list = []
    for p in projects:
        project_list.append({"id": p.get("id"), "path": p.get("worktree")})
    return project_list
