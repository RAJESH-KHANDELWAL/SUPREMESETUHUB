"""Persistent project and revision service for the SupremeSetuHub Editor.

This module manages editable project metadata and revision snapshots. It deliberately
does not claim to render images/audio/video; media engines are separate adapters.
"""
from __future__ import annotations

import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class EditorError(ValueError):
    """Raised when an editor operation violates its contract."""


class EditorStore:
    def __init__(self, database: str | Path = "editor.sqlite3") -> None:
        self.database = str(database)
        if self.database != ":memory:":
            Path(self.database).parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def _initialize(self) -> None:
        with self._connect() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS editor_projects (
                    project_id TEXT PRIMARY KEY,
                    owner_id TEXT NOT NULL,
                    title TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    latest_revision INTEGER NOT NULL DEFAULT 0
                );
                CREATE TABLE IF NOT EXISTS editor_revisions (
                    project_id TEXT NOT NULL REFERENCES editor_projects(project_id),
                    revision INTEGER NOT NULL,
                    snapshot_json TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    note TEXT NOT NULL DEFAULT '',
                    PRIMARY KEY (project_id, revision)
                );
            """)

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def _required(value: str, field: str) -> str:
        value = str(value).strip()
        if not value:
            raise EditorError(f"{field} is required")
        return value

    def create_project(self, owner_id: str, title: str) -> dict[str, Any]:
        owner_id = self._required(owner_id, "owner_id")
        title = self._required(title, "title")
        if len(title) > 200:
            raise EditorError("title must be 200 characters or fewer")
        project_id, now = str(uuid.uuid4()), self._now()
        with self._connect() as db:
            db.execute(
                "INSERT INTO editor_projects(project_id,owner_id,title,created_at,updated_at) VALUES(?,?,?,?,?)",
                (project_id, owner_id, title, now, now),
            )
        return self.get_project(project_id, owner_id)

    def get_project(self, project_id: str, owner_id: str) -> dict[str, Any]:
        with self._connect() as db:
            row = db.execute(
                "SELECT * FROM editor_projects WHERE project_id=? AND owner_id=?",
                (self._required(project_id, "project_id"), self._required(owner_id, "owner_id")),
            ).fetchone()
        if row is None:
            raise EditorError("project not found")
        return dict(row)

    def save_revision(
        self, project_id: str, owner_id: str, snapshot: dict[str, Any], note: str = ""
    ) -> dict[str, Any]:
        if not isinstance(snapshot, dict):
            raise EditorError("snapshot must be an object")
        encoded = json.dumps(snapshot, ensure_ascii=False, sort_keys=True)
        if len(encoded.encode("utf-8")) > 2_000_000:
            raise EditorError("snapshot exceeds the 2 MB metadata limit")
        now = self._now()
        with self._connect() as db:
            project = db.execute(
                "SELECT latest_revision FROM editor_projects WHERE project_id=? AND owner_id=?",
                (self._required(project_id, "project_id"), self._required(owner_id, "owner_id")),
            ).fetchone()
            if project is None:
                raise EditorError("project not found")
            revision = int(project["latest_revision"]) + 1
            db.execute(
                "INSERT INTO editor_revisions(project_id,revision,snapshot_json,created_at,note) VALUES(?,?,?,?,?)",
                (project_id, revision, encoded, now, str(note)[:500]),
            )
            db.execute(
                "UPDATE editor_projects SET latest_revision=?,updated_at=? WHERE project_id=?",
                (revision, now, project_id),
            )
        return self.get_revision(project_id, owner_id, revision)

    def autosave_checkpoint(
        self, project_id: str, owner_id: str, snapshot: dict[str, Any]
    ) -> dict[str, Any]:
        return self.save_revision(project_id, owner_id, snapshot, note="autosave")

    def get_revision(self, project_id: str, owner_id: str, revision: int) -> dict[str, Any]:
        self.get_project(project_id, owner_id)
        with self._connect() as db:
            row = db.execute(
                """SELECT r.* FROM editor_revisions r
                   JOIN editor_projects p ON p.project_id=r.project_id
                   WHERE r.project_id=? AND p.owner_id=? AND r.revision=?""",
                (project_id, owner_id, int(revision)),
            ).fetchone()
        if row is None:
            raise EditorError("revision not found")
        result = dict(row)
        result["snapshot"] = json.loads(result.pop("snapshot_json"))
        return result

    def list_revisions(self, project_id: str, owner_id: str) -> list[dict[str, Any]]:
        self.get_project(project_id, owner_id)
        with self._connect() as db:
            rows = db.execute(
                """SELECT revision,created_at,note FROM editor_revisions
                   WHERE project_id=? ORDER BY revision DESC""", (project_id,)
            ).fetchall()
        return [dict(row) for row in rows]

    def restore_revision(self, project_id: str, owner_id: str, revision: int) -> dict[str, Any]:
        source = self.get_revision(project_id, owner_id, revision)
        return self.save_revision(
            project_id, owner_id, source["snapshot"], note=f"restored from revision {revision}"
        )
