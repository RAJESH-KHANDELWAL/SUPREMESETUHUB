"""Owner-scoped download job queue with URL safety and explicit state transitions.

This module schedules and tracks jobs; a configured provider/worker must perform
the actual transfer. It never bypasses DRM, authentication, or platform controls.
"""
from __future__ import annotations

import ipaddress
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit


class DownloaderError(ValueError):
    pass


class DownloadQueue:
    STATES = {"queued", "running", "paused", "completed", "failed", "cancelled"}

    def __init__(self, database: str | Path = "downloads.sqlite3") -> None:
        self.database = str(database)
        if self.database != ":memory:":
            Path(self.database).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS download_jobs (
                job_id TEXT PRIMARY KEY, owner_id TEXT NOT NULL, source_url TEXT NOT NULL,
                status TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
                bytes_received INTEGER NOT NULL DEFAULT 0, error TEXT NOT NULL DEFAULT ''
            )""")

    def _connect(self):
        db = sqlite3.connect(self.database)
        db.row_factory = sqlite3.Row
        return db

    @staticmethod
    def _now():
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def validate_source_url(url: str) -> str:
        value = str(url).strip()
        parsed = urlsplit(value)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            raise DownloaderError("Only absolute HTTP/HTTPS source URLs are accepted")
        host = parsed.hostname.lower().rstrip(".")
        if host in {"localhost", "localhost.localdomain"} or host.endswith(".local"):
            raise DownloaderError("Local network destinations are not allowed")
        try:
            address = ipaddress.ip_address(host)
        except ValueError:
            address = None
        if address and (address.is_private or address.is_loopback or address.is_link_local
                        or address.is_reserved or address.is_multicast or address.is_unspecified):
            raise DownloaderError("Private or non-public IP destinations are not allowed")
        if parsed.username or parsed.password:
            raise DownloaderError("Credentials must not be embedded in source URLs")
        return value

    def create_job(self, owner_id: str, source_url: str, authorized: bool = False):
        owner = str(owner_id).strip()
        if not owner:
            raise DownloaderError("owner_id is required")
        if authorized is not True:
            raise DownloaderError("User authorization for this source is required")
        url = self.validate_source_url(source_url)
        now, job_id = self._now(), str(uuid.uuid4())
        with self._connect() as db:
            db.execute(
                "INSERT INTO download_jobs(job_id,owner_id,source_url,status,created_at,updated_at) VALUES(?,?,?,?,?,?)",
                (job_id, owner, url, "queued", now, now),
            )
        return self.get_job(job_id, owner)

    def get_job(self, job_id: str, owner_id: str):
        with self._connect() as db:
            row = db.execute(
                "SELECT * FROM download_jobs WHERE job_id=? AND owner_id=?",
                (str(job_id), str(owner_id)),
            ).fetchone()
        if row is None:
            raise DownloaderError("download job not found")
        return dict(row)

    def list_jobs(self, owner_id: str):
        with self._connect() as db:
            rows = db.execute(
                "SELECT * FROM download_jobs WHERE owner_id=? ORDER BY created_at DESC",
                (str(owner_id),),
            ).fetchall()
        return [dict(row) for row in rows]

    def transition(self, job_id: str, owner_id: str, new_status: str,
                   bytes_received: int | None = None, error: str = ""):
        allowed = {
            "queued": {"running", "cancelled"},
            "running": {"paused", "completed", "failed", "cancelled"},
            "paused": {"running", "cancelled"},
            "failed": {"queued", "cancelled"},
            "completed": set(),
            "cancelled": set(),
        }
        if new_status not in self.STATES:
            raise DownloaderError("unknown download status")
        with self._connect() as db:
            row = db.execute(
                "SELECT status,bytes_received FROM download_jobs WHERE job_id=? AND owner_id=?",
                (str(job_id), str(owner_id)),
            ).fetchone()
            if row is None:
                raise DownloaderError("download job not found")
            if new_status not in allowed[row["status"]]:
                raise DownloaderError(f"invalid transition: {row['status']} -> {new_status}")
            received = row["bytes_received"] if bytes_received is None else int(bytes_received)
            if received < row["bytes_received"] or received < 0:
                raise DownloaderError("bytes_received cannot decrease or be negative")
            db.execute(
                "UPDATE download_jobs SET status=?,bytes_received=?,error=?,updated_at=? WHERE job_id=?",
                (new_status, received, str(error)[:500], self._now(), str(job_id)),
            )
        return self.get_job(job_id, owner_id)

    def retry(self, job_id: str, owner_id: str):
        return self.transition(job_id, owner_id, "queued", error="")
