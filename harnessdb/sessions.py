from __future__ import annotations

import hashlib
import time
from dataclasses import dataclass

from harnessdb.json_store import read_json, write_json
from harnessdb.project import Project


@dataclass(frozen=True)
class Session:
    session_id: str
    project_id: str
    client_kind: str
    client_instance_id: str
    agent_id: str
    label: str
    created_at: float
    updated_at: float
    ended_at: float | None = None


class SessionStore:
    def __init__(self, project: Project):
        self.project = project
        self.path = project.storage_dir / "sessions" / "sessions.json"

    def _load(self) -> dict:
        return read_json(self.path, {"sessions": {}, "active": {}})

    def _save(self, payload: dict) -> None:
        write_json(self.path, payload)

    def key(self, client_kind: str, client_instance_id: str, agent_id: str) -> str:
        return f"{client_kind}:{client_instance_id}:{agent_id}"

    def start(
        self,
        *,
        client_kind: str = "mcp",
        client_instance_id: str = "default",
        agent_id: str = "default",
        label: str = "",
    ) -> Session:
        payload = self._load()
        now = time.time()
        seed = f"{self.project.project_id}:{client_kind}:{client_instance_id}:{agent_id}:{now}"
        session_id = hashlib.sha256(seed.encode("utf-8")).hexdigest()[:16]
        session = Session(
            session_id=session_id,
            project_id=self.project.project_id,
            client_kind=client_kind,
            client_instance_id=client_instance_id,
            agent_id=agent_id,
            label=label,
            created_at=now,
            updated_at=now,
        )
        payload.setdefault("sessions", {})[session_id] = session.__dict__
        payload.setdefault("active", {})[self.key(client_kind, client_instance_id, agent_id)] = session_id
        self._save(payload)
        return session

    def get(self, session_id: str) -> Session:
        raw = self._load().get("sessions", {}).get(session_id)
        if raw is None:
            raise KeyError(f"unknown session_id: {session_id}")
        return Session(**raw)

    def active_or_create(
        self,
        *,
        session_id: str | None = None,
        client_kind: str = "mcp",
        client_instance_id: str = "default",
        agent_id: str = "default",
    ) -> Session:
        if session_id:
            return self.get(session_id)
        payload = self._load()
        active_id = payload.get("active", {}).get(self.key(client_kind, client_instance_id, agent_id))
        if active_id:
            return Session(**payload["sessions"][active_id])
        return self.start(
            client_kind=client_kind,
            client_instance_id=client_instance_id,
            agent_id=agent_id,
        )

    def list(self) -> list[Session]:
        payload = self._load()
        return [Session(**raw) for raw in payload.get("sessions", {}).values()]

    def end(self, session_id: str) -> Session:
        payload = self._load()
        raw = payload.get("sessions", {}).get(session_id)
        if raw is None:
            raise KeyError(f"unknown session_id: {session_id}")
        now = time.time()
        raw["updated_at"] = now
        raw["ended_at"] = now
        self._save(payload)
        return Session(**raw)
