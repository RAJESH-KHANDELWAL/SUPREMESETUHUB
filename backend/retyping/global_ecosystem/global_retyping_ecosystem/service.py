"""Provider-agnostic OCR/transcription intake and editable text revision service.

This service does not contain OCR or speech-recognition models. A trusted adapter must
extract text; this layer validates and stores its output with source traceability.
"""
from __future__ import annotations

import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable


class RetypingError(ValueError):
    """Raised when extraction or revision data violates the service contract."""


class RetypingStore:
    SOURCE_TYPES = {"image", "pdf", "audio", "video", "manual"}
    STATUSES = {"needs_review", "reviewed"}

    def __init__(
        self,
        database: str | Path = "retyping.sqlite3",
        extractor: Callable[..., dict[str, Any]] | None = None,
    ) -> None:
        self.database = str(database)
        self.extractor = extractor
        if self.database != ":memory:":
            Path(self.database).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS retyping_jobs (
                    job_id TEXT PRIMARY KEY,
                    owner_id TEXT NOT NULL,
                    source_type TEXT NOT NULL,
                    source_ref TEXT NOT NULL,
                    source_name TEXT NOT NULL DEFAULT '',
                    source_language TEXT,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS retyping_revisions (
                    job_id TEXT NOT NULL REFERENCES retyping_jobs(job_id),
                    revision INTEGER NOT NULL,
                    extracted_text TEXT NOT NULL,
                    segments_json TEXT NOT NULL,
                    confidence REAL,
                    review_status TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    note TEXT NOT NULL DEFAULT '',
                    PRIMARY KEY(job_id, revision)
                );
            """)

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.database)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        return db

    @staticmethod
    def _required(value: str, field: str) -> str:
        value = str(value or "").strip()
        if not value:
            raise RetypingError(f"{field} is required")
        return value

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def _validate_segments(segments: Any) -> list[dict[str, Any]]:
        if segments is None:
            return []
        if not isinstance(segments, list):
            raise RetypingError("segments must be a list")
        clean = []
        for item in segments:
            if not isinstance(item, dict) or not isinstance(item.get("text"), str):
                raise RetypingError("each segment must be an object containing text")
            segment = {"text": item["text"]}
            for key in ("page", "start_seconds", "end_seconds", "label"):
                if key in item:
                    segment[key] = item[key]
            if "confidence" in item:
                try:
                    score = float(item["confidence"])
                except (TypeError, ValueError) as exc:
                    raise RetypingError("segment confidence must be numeric") from exc
                if not 0 <= score <= 1:
                    raise RetypingError("segment confidence must be between 0 and 1")
                segment["confidence"] = score
            clean.append(segment)
        return clean

    def create_job(
        self, owner_id: str, source_type: str, source_ref: str,
        source_name: str = "", source_language: str | None = None,
    ) -> dict[str, Any]:
        owner_id = self._required(owner_id, "owner_id")
        source_type = self._required(source_type, "source_type").lower()
        if source_type not in self.SOURCE_TYPES:
            raise RetypingError(f"source_type must be one of: {', '.join(sorted(self.SOURCE_TYPES))}")
        source_ref = self._required(source_ref, "source_ref")
        if len(source_ref) > 2048:
            raise RetypingError("source_ref exceeds 2048 characters")
        job_id, now = str(uuid.uuid4()), self._now()
        with self._connect() as db:
            db.execute(
                """INSERT INTO retyping_jobs
                (job_id,owner_id,source_type,source_ref,source_name,source_language,status,created_at,updated_at)
                VALUES(?,?,?,?,?,?,?, ?,?)""",
                (job_id, owner_id, source_type, source_ref, str(source_name)[:255],
                 source_language, "queued", now, now),
            )
        return self.get_job(owner_id, job_id)

    def get_job(self, owner_id: str, job_id: str) -> dict[str, Any]:
        with self._connect() as db:
            row = db.execute(
                "SELECT * FROM retyping_jobs WHERE owner_id=? AND job_id=?",
                (self._required(owner_id, "owner_id"), self._required(job_id, "job_id")),
            ).fetchone()
        if row is None:
            raise RetypingError("job not found")
        return dict(row)

    def extract(self, owner_id: str, job_id: str) -> dict[str, Any]:
        job = self.get_job(owner_id, job_id)
        if job["source_type"] == "manual":
            raise RetypingError("manual jobs must use save_manual_text")
        if self.extractor is None:
            raise RetypingError("no OCR/transcription provider is configured")
        result = self.extractor(
            source_type=job["source_type"],
            source_ref=job["source_ref"],
            source_name=job["source_name"],
            source_language=job["source_language"],
        )
        if not isinstance(result, dict):
            raise RetypingError("extractor must return an object")
        extracted_text = self._required(result.get("text", ""), "extractor text")
        segments = self._validate_segments(result.get("segments", []))
        confidence = result.get("confidence")
        if confidence is not None:
            try:
                confidence = float(confidence)
            except (TypeError, ValueError) as exc:
                raise RetypingError("confidence must be numeric") from exc
            if not 0 <= confidence <= 1:
                raise RetypingError("confidence must be between 0 and 1")
        return self._save_revision(
            owner_id, job_id, extracted_text, segments, confidence,
            note="provider extraction",
        )

    def save_manual_text(
        self, owner_id: str, job_id: str, text: str,
        segments: list[dict[str, Any]] | None = None, note: str = "manual entry",
    ) -> dict[str, Any]:
        job = self.get_job(owner_id, job_id)
        if job["source_type"] != "manual":
            raise RetypingError("manual text can only be added to a manual source job")
        return self._save_revision(
            owner_id, job_id, self._required(text, "text"),
            self._validate_segments(segments), None, note=note,
        )

    def _save_revision(
        self, owner_id: str, job_id: str, text: str,
        segments: list[dict[str, Any]], confidence: float | None, note: str,
    ) -> dict[str, Any]:
        if len(text) > 2_000_000:
            raise RetypingError("extracted text exceeds the 2 MB character limit")
        now = self._now()
        # Model confidence is not a human quality check; every new extraction needs review.
        review_status = "needs_review"
        with self._connect() as db:
            job = db.execute(
                "SELECT job_id FROM retyping_jobs WHERE owner_id=? AND job_id=?",
                (owner_id, job_id),
            ).fetchone()
            if job is None:
                raise RetypingError("job not found")
            latest = db.execute(
                "SELECT COALESCE(MAX(revision),0) AS n FROM retyping_revisions WHERE job_id=?",
                (job_id,),
            ).fetchone()["n"]
            revision = int(latest) + 1
            db.execute(
                """INSERT INTO retyping_revisions
                (job_id,revision,extracted_text,segments_json,confidence,review_status,created_at,note)
                VALUES(?,?,?,?,?,?,?,?)""",
                (job_id, revision, text, json.dumps(segments, ensure_ascii=False),
                 confidence, review_status, now, str(note)[:500]),
            )
            db.execute(
                "UPDATE retyping_jobs SET status=?,updated_at=? WHERE job_id=?",
                (review_status, now, job_id),
            )
        return self.get_revision(owner_id, job_id, revision)

    def mark_reviewed(self, owner_id: str, job_id: str, revision: int) -> dict[str, Any]:
        self.get_revision(owner_id, job_id, revision)
        with self._connect() as db:
            db.execute(
                "UPDATE retyping_revisions SET review_status='reviewed' WHERE job_id=? AND revision=?",
                (job_id, int(revision)),
            )
            db.execute(
                "UPDATE retyping_jobs SET status='reviewed',updated_at=? WHERE job_id=?",
                (self._now(), job_id),
            )
        return self.get_revision(owner_id, job_id, revision)

    def get_revision(self, owner_id: str, job_id: str, revision: int) -> dict[str, Any]:
        self.get_job(owner_id, job_id)
        with self._connect() as db:
            row = db.execute(
                """SELECT r.* FROM retyping_revisions r
                JOIN retyping_jobs j ON j.job_id=r.job_id
                WHERE j.owner_id=? AND r.job_id=? AND r.revision=?""",
                (owner_id, job_id, int(revision)),
            ).fetchone()
        if row is None:
            raise RetypingError("revision not found")
        result = dict(row)
        result["segments"] = json.loads(result.pop("segments_json"))
        return result

    def list_revisions(self, owner_id: str, job_id: str) -> list[dict[str, Any]]:
        self.get_job(owner_id, job_id)
        with self._connect() as db:
            rows = db.execute(
                """SELECT revision,confidence,review_status,created_at,note
                FROM retyping_revisions WHERE job_id=? ORDER BY revision DESC""",
                (job_id,),
            ).fetchall()
        return [dict(row) for row in rows]
