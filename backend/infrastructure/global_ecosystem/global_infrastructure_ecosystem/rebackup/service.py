"""Metadata-only rebackup planning service.

This service records a secondary-copy plan. It does not copy files or contact
storage providers; execution remains explicitly disabled until an adapter is
implemented and verified.
"""

from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from backend.database.controller import DatabaseController

from .model import RebackupInfo


class RebackupService:
    def __init__(self):
        self.database = DatabaseController()
        self.initialize()

    def initialize(self) -> None:
        self.database.execute(
            """
            CREATE TABLE IF NOT EXISTS rebackups (
                rebackup_id TEXT PRIMARY KEY,
                source_backup_id TEXT NOT NULL,
                target_storage_id TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'PLANNED',
                created_at TEXT NOT NULL,
                UNIQUE(source_backup_id, target_storage_id)
            )
            """
        )

    def create_plan(self, source_backup_id: str, target_storage_id: str) -> RebackupInfo:
        source_backup_id = source_backup_id.strip()
        target_storage_id = target_storage_id.strip()
        if not source_backup_id or not target_storage_id:
            raise ValueError("source_backup_id and target_storage_id are required")

        source = self.database.fetchone(
            "SELECT backup_id, storage_id FROM backups WHERE backup_id = ?",
            (source_backup_id,),
        )
        if source is None:
            raise ValueError(f"Source backup not found: {source_backup_id}")

        target = self.database.fetchone(
            "SELECT storage_id FROM storage WHERE storage_id = ?",
            (target_storage_id,),
        )
        if target is None:
            raise ValueError(f"Target storage not found: {target_storage_id}")

        if source["storage_id"] and source["storage_id"] == target_storage_id:
            raise ValueError("Target storage must differ from the source backup storage")

        existing = self.database.fetchone(
            """
            SELECT rebackup_id, source_backup_id, target_storage_id, status, created_at
            FROM rebackups
            WHERE source_backup_id = ? AND target_storage_id = ?
            """,
            (source_backup_id, target_storage_id),
        )
        if existing is not None:
            return RebackupInfo(**dict(existing))

        rebackup_id = f"RBK-{uuid4().hex[:12].upper()}"
        created_at = datetime.now(timezone.utc).isoformat()
        self.database.execute(
            """
            INSERT INTO rebackups (
                rebackup_id, source_backup_id, target_storage_id, status, created_at
            ) VALUES (?, ?, ?, 'PLANNED', ?)
            """,
            (rebackup_id, source_backup_id, target_storage_id, created_at),
        )
        return RebackupInfo(
            rebackup_id=rebackup_id,
            source_backup_id=source_backup_id,
            target_storage_id=target_storage_id,
            status="PLANNED",
            created_at=created_at,
        )

    def get(self, rebackup_id: str) -> RebackupInfo | None:
        row = self.database.fetchone(
            """
            SELECT rebackup_id, source_backup_id, target_storage_id, status, created_at
            FROM rebackups WHERE rebackup_id = ?
            """,
            (rebackup_id,),
        )
        return RebackupInfo(**dict(row)) if row is not None else None

    def list_all(self) -> list[RebackupInfo]:
        rows = self.database.fetchall(
            """
            SELECT rebackup_id, source_backup_id, target_storage_id, status, created_at
            FROM rebackups ORDER BY created_at DESC
            """
        )
        return [RebackupInfo(**dict(row)) for row in rows]
