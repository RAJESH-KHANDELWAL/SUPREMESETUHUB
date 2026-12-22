"""Agreement lifecycle service with immutable revisions and audit events.

This service records workflow state and references to external execution evidence.
It does not provide legal advice, verify signatures, or determine enforceability.
"""
from __future__ import annotations

import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path


class AgreementError(ValueError):
    pass


class AgreementStore:
    def __init__(self, database: str | Path = "agreements.sqlite3"):
        self.database = str(database)
        if self.database != ":memory:":
            Path(self.database).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS agreements (
                    agreement_id TEXT PRIMARY KEY, owner_id TEXT NOT NULL,
                    title TEXT NOT NULL, status TEXT NOT NULL,
                    latest_revision INTEGER NOT NULL DEFAULT 0,
                    created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
                    execution_evidence_ref TEXT NOT NULL DEFAULT ''
                );
                CREATE TABLE IF NOT EXISTS agreement_revisions (
                    agreement_id TEXT NOT NULL REFERENCES agreements(agreement_id),
                    revision INTEGER NOT NULL, content_json TEXT NOT NULL,
                    created_at TEXT NOT NULL, author_id TEXT NOT NULL,
                    PRIMARY KEY(agreement_id, revision)
                );
                CREATE TABLE IF NOT EXISTS agreement_audit (
                    event_id TEXT PRIMARY KEY, agreement_id TEXT NOT NULL,
                    actor_id TEXT NOT NULL, action TEXT NOT NULL,
                    details_json TEXT NOT NULL, created_at TEXT NOT NULL
                );
            """)

    def _connect(self):
        db = sqlite3.connect(self.database)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        return db

    @staticmethod
    def _now():
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def _required(value, name):
        result = str(value).strip()
        if not result:
            raise AgreementError(f"{name} is required")
        return result

    def _audit(self, db, agreement_id, actor_id, action, details=None):
        db.execute(
            "INSERT INTO agreement_audit VALUES(?,?,?,?,?,?)",
            (str(uuid.uuid4()), agreement_id, actor_id, action,
             json.dumps(details or {}, ensure_ascii=False, sort_keys=True), self._now()),
        )

    def create_agreement(self, owner_id: str, title: str, content: dict):
        owner = self._required(owner_id, "owner_id")
        title = self._required(title, "title")
        if not isinstance(content, dict):
            raise AgreementError("content must be an object")
        agreement_id, now = str(uuid.uuid4()), self._now()
        encoded = json.dumps(content, ensure_ascii=False, sort_keys=True)
        with self._connect() as db:
            db.execute(
                "INSERT INTO agreements(agreement_id,owner_id,title,status,latest_revision,created_at,updated_at) VALUES(?,?,?,?,?,?,?)",
                (agreement_id, owner, title, "draft", 1, now, now),
            )
            db.execute(
                "INSERT INTO agreement_revisions VALUES(?,?,?,?,?)",
                (agreement_id, 1, encoded, now, owner),
            )
            self._audit(db, agreement_id, owner, "created", {"revision": 1})
        return self.get_agreement(agreement_id, owner)

    def get_agreement(self, agreement_id: str, actor_id: str):
        with self._connect() as db:
            row = db.execute(
                "SELECT * FROM agreements WHERE agreement_id=? AND owner_id=?",
                (self._required(agreement_id, "agreement_id"), self._required(actor_id, "actor_id")),
            ).fetchone()
        if row is None:
            raise AgreementError("agreement not found")
        return dict(row)

    def save_revision(self, agreement_id: str, actor_id: str, content: dict):
        if not isinstance(content, dict):
            raise AgreementError("content must be an object")
        encoded = json.dumps(content, ensure_ascii=False, sort_keys=True)
        now = self._now()
        with self._connect() as db:
            row = db.execute(
                "SELECT status,latest_revision FROM agreements WHERE agreement_id=? AND owner_id=?",
                (agreement_id, actor_id),
            ).fetchone()
            if row is None:
                raise AgreementError("agreement not found")
            if row["status"] not in {"draft", "in_review"}:
                raise AgreementError("revisions are locked after approval or archival")
            revision = int(row["latest_revision"]) + 1
            db.execute("INSERT INTO agreement_revisions VALUES(?,?,?,?,?)",
                       (agreement_id, revision, encoded, now, actor_id))
            db.execute("UPDATE agreements SET latest_revision=?,updated_at=? WHERE agreement_id=?",
                       (revision, now, agreement_id))
            self._audit(db, agreement_id, actor_id, "revision_saved", {"revision": revision})
        return self.get_revision(agreement_id, actor_id, revision)

    def get_revision(self, agreement_id: str, actor_id: str, revision: int):
        self.get_agreement(agreement_id, actor_id)
        with self._connect() as db:
            row = db.execute(
                """SELECT r.* FROM agreement_revisions r JOIN agreements a
                   ON a.agreement_id=r.agreement_id
                   WHERE r.agreement_id=? AND a.owner_id=? AND r.revision=?""",
                (agreement_id, actor_id, int(revision)),
            ).fetchone()
        if row is None:
            raise AgreementError("revision not found")
        result = dict(row)
        result["content"] = json.loads(result.pop("content_json"))
        return result

    def submit_for_review(self, agreement_id: str, actor_id: str):
        return self._change_status(agreement_id, actor_id, "draft", "in_review", "submitted_for_review")

    def record_approval(self, agreement_id: str, actor_id: str, approved: bool):
        if approved is not True:
            raise AgreementError("approval must be explicitly true")
        return self._change_status(agreement_id, actor_id, "in_review", "approved", "approved")

    def attach_execution_evidence(self, agreement_id: str, actor_id: str,
                                  evidence_ref: str, verified: bool = False):
        ref = self._required(evidence_ref, "evidence_ref")
        if verified is not True:
            raise AgreementError("execution evidence must be verified by an authorized signing integration")
        with self._connect() as db:
            row = db.execute(
                "SELECT status FROM agreements WHERE agreement_id=? AND owner_id=?",
                (agreement_id, actor_id),
            ).fetchone()
            if row is None:
                raise AgreementError("agreement not found")
            if row["status"] != "approved":
                raise AgreementError("only approved agreements can be marked executed")
            db.execute(
                "UPDATE agreements SET status='executed',execution_evidence_ref=?,updated_at=? WHERE agreement_id=?",
                (ref, self._now(), agreement_id),
            )
            self._audit(db, agreement_id, actor_id, "execution_evidence_attached", {"evidence_ref": ref})
        return self.get_agreement(agreement_id, actor_id)

    def archive(self, agreement_id: str, actor_id: str):
        return self._change_status(agreement_id, actor_id, {"approved", "executed"}, "archived", "archived")

    def _change_status(self, agreement_id, actor_id, expected, target, action):
        with self._connect() as db:
            row = db.execute(
                "SELECT status FROM agreements WHERE agreement_id=? AND owner_id=?",
                (agreement_id, actor_id),
            ).fetchone()
            if row is None:
                raise AgreementError("agreement not found")
            allowed = expected if isinstance(expected, set) else {expected}
            if row["status"] not in allowed:
                raise AgreementError(f"cannot transition from {row['status']} to {target}")
            db.execute("UPDATE agreements SET status=?,updated_at=? WHERE agreement_id=?",
                       (target, self._now(), agreement_id))
            self._audit(db, agreement_id, actor_id, action, {"status": target})
        return self.get_agreement(agreement_id, actor_id)

    def audit_history(self, agreement_id: str, actor_id: str):
        self.get_agreement(agreement_id, actor_id)
        with self._connect() as db:
            rows = db.execute(
                "SELECT actor_id,action,details_json,created_at FROM agreement_audit WHERE agreement_id=? ORDER BY created_at",
                (agreement_id,),
            ).fetchall()
        return [{**dict(row), "details": json.loads(row["details_json"])} for row in rows]
