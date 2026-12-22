"""Verified local SQLite backup artifacts.

This module creates physical SQLite snapshots and integrity manifests. It never
claims encryption: deployments must add an approved encryption/key-management
adapter before storing sensitive production backups.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from backend.database.controller import DatabaseController
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.backup.service import BackupService
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.storage.service import StorageService


class BackupArtifactService:
    """Create and verify local SQLite snapshots under an operator-configured root."""

    def __init__(self, database: DatabaseController | None = None,
                 backup_service: BackupService | None = None,
                 storage_service: StorageService | None = None,
                 backup_root: str | None = None):
        self.database = database or DatabaseController()
        self.backups = backup_service or BackupService()
        self.storage = storage_service or StorageService()
        configured_root = backup_root or os.getenv("SUPREME_BACKUP_ROOT", "")
        if not configured_root:
            raise RuntimeError("Set SUPREME_BACKUP_ROOT to an approved persistent backup directory.")
        self.root = Path(configured_root).expanduser().resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.database.execute("""
            CREATE TABLE IF NOT EXISTS backup_artifacts (
                backup_id TEXT PRIMARY KEY,
                artifact_path TEXT NOT NULL,
                manifest_path TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                size_bytes INTEGER NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        self.database.execute("""
            CREATE TABLE IF NOT EXISTS backup_replicas (
                replica_id TEXT PRIMARY KEY,
                source_backup_id TEXT NOT NULL,
                target_storage_id TEXT NOT NULL,
                artifact_path TEXT NOT NULL,
                manifest_path TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                created_at TEXT NOT NULL,
                UNIQUE(source_backup_id, target_storage_id)
            )
        """)
        self.database.execute("""
            CREATE TABLE IF NOT EXISTS recovery_operations (
                recovery_id TEXT PRIMARY KEY,
                source_backup_id TEXT NOT NULL,
                operation_type TEXT NOT NULL,
                parent_recovery_id TEXT NOT NULL DEFAULT '',
                restored_path TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

    @staticmethod
    def _digest(path: Path) -> str:
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()

    @staticmethod
    def _safe_id(value: str, label: str) -> str:
        value = (value or "").strip()
        if not re.fullmatch(r"[A-Za-z0-9_-]{3,80}", value):
            raise ValueError(f"Invalid {label}.")
        return value

    def _storage_directory(self, storage_id: str) -> Path:
        storage_id = self._safe_id(storage_id, "storage_id")
        record = self.storage.get(storage_id)
        if record is None:
            raise ValueError("Storage ID is not registered.")
        if str(record.status).upper() not in {"ACTIVE", "READY"}:
            raise RuntimeError("Target storage must be ACTIVE or READY.")
        directory = (self.root / storage_id).resolve()
        if self.root not in directory.parents:
            raise ValueError("Storage path escaped the configured backup root.")
        directory.mkdir(parents=True, exist_ok=True)
        return directory

    def create_database_backup(self, name: str, storage_id: str,
                               retention_days: int = 30) -> dict:
        source_db = Path(self.database.service.db_path).expanduser().resolve()
        if not source_db.is_file():
            raise FileNotFoundError(f"Configured SQLite database does not exist: {source_db}")
        target_dir = self._storage_directory(storage_id)
        backup_id = f"BKP-{uuid4().hex[:12].upper()}"
        final_db = target_dir / f"{backup_id}.sqlite3"
        temp_db = target_dir / f".{backup_id}.tmp"
        manifest_path = target_dir / f"{backup_id}.manifest.json"
        try:
            with sqlite3.connect(str(source_db)) as source, sqlite3.connect(str(temp_db)) as target:
                source.backup(target)
                target.execute("PRAGMA integrity_check")
            with sqlite3.connect(str(temp_db)) as check_db:
                check = check_db.execute("PRAGMA integrity_check").fetchone()
            if not check or check[0] != "ok":
                raise RuntimeError("SQLite integrity check failed; backup was not published.")
            digest = self._digest(temp_db)
            size_bytes = temp_db.stat().st_size
            os.replace(temp_db, final_db)
            created_at = datetime.now(timezone.utc).isoformat()
            manifest = {
                "backup_id": backup_id,
                "source_type": "SQLITE_DATABASE",
                "source_path": str(source_db),
                "artifact_file": final_db.name,
                "sha256": digest,
                "size_bytes": size_bytes,
                "created_at": created_at,
                "integrity_check": "ok",
                "encrypted": False,
            }
            temp_manifest = manifest_path.with_suffix(".json.tmp")
            temp_manifest.write_text(json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8")
            os.replace(temp_manifest, manifest_path)
            self.database.execute(
                """INSERT INTO backups (
                       backup_id, name, backup_type, source_type, source_id,
                       storage_id, provider, size_gb, status, retention_days,
                       encrypted, description, created_at, updated_at
                   ) VALUES (?, ?, 'DATABASE', 'SQLITE_DATABASE', ?, ?, 'LOCAL_FILESYSTEM',
                             ?, 'COMPLETED', ?, 0,
                             'Physical SQLite snapshot; SHA-256 manifest verified.',
                             ?, ?)""",
                (backup_id, name, str(source_db), storage_id, size_bytes / (1024 ** 3),
                 retention_days, created_at, created_at),
            )
            self.database.execute(
                """INSERT INTO backup_artifacts
                   (backup_id, artifact_path, manifest_path, sha256, size_bytes, created_at)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (backup_id, str(final_db), str(manifest_path), digest, size_bytes, created_at),
            )
            return {"backup_id": backup_id, "status": "COMPLETED", "artifact_path": str(final_db),
                    "manifest_path": str(manifest_path), "sha256": digest, "size_bytes": size_bytes,
                    "encrypted": False, "integrity_check": "ok"}
        except Exception:
            temp_db.unlink(missing_ok=True)
            if final_db.exists():
                final_db.unlink()
            manifest_path.unlink(missing_ok=True)
            raise

    def verify_backup(self, backup_id: str) -> dict:
        backup_id = self._safe_id(backup_id, "backup_id")
        row = self.database.fetchone(
            "SELECT artifact_path, manifest_path, sha256, size_bytes FROM backup_artifacts WHERE backup_id = ?",
            (backup_id,),
        )
        if row is None:
            raise ValueError("Physical backup artifact not found.")
        artifact = Path(row["artifact_path"]).resolve()
        manifest_path = Path(row["manifest_path"]).resolve()
        if self.root not in artifact.parents or self.root not in manifest_path.parents:
            raise ValueError("Backup artifact is outside the configured backup root.")
        if not artifact.is_file() or not manifest_path.is_file():
            raise FileNotFoundError("Backup artifact or manifest is missing.")
        actual = self._digest(artifact)
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        valid = (
            manifest.get("backup_id") == backup_id
            and actual == row["sha256"] == manifest.get("sha256")
            and artifact.stat().st_size == int(row["size_bytes"])
        )
        if not valid:
            raise RuntimeError("Backup integrity verification failed.")
        return {"backup_id": backup_id, "verified": True, "sha256": actual,
                "size_bytes": artifact.stat().st_size, "encrypted": False}

    def create_secondary_copy(self, backup_id: str, target_storage_id: str) -> dict:
        verified = self.verify_backup(backup_id)
        target_dir = self._storage_directory(target_storage_id)
        source = self.database.fetchone(
            """SELECT a.artifact_path, a.manifest_path, b.storage_id
               FROM backup_artifacts a JOIN backups b ON b.backup_id = a.backup_id
               WHERE a.backup_id = ?""",
            (backup_id,),
        )
        if source is None:
            raise ValueError("Source backup metadata is missing.")
        if source["storage_id"] == target_storage_id:
            raise ValueError("Secondary storage must differ from the source backup storage.")
        destination = target_dir / f"{backup_id}.replica.sqlite3"
        manifest_destination = target_dir / f"{backup_id}.replica.manifest.json"
        if destination.exists() or manifest_destination.exists():
            raise FileExistsError("Replica already exists; refusing to overwrite it.")
        shutil.copy2(source["artifact_path"], destination)
        shutil.copy2(source["manifest_path"], manifest_destination)
        replica_digest = self._digest(destination)
        if replica_digest != verified["sha256"]:
            destination.unlink(missing_ok=True)
            manifest_destination.unlink(missing_ok=True)
            raise RuntimeError("Secondary copy checksum mismatch.")
        replica_id = f"RPL-{uuid4().hex[:12].upper()}"
        created_at = datetime.now(timezone.utc).isoformat()
        self.database.execute(
            """INSERT INTO backup_replicas
               (replica_id, source_backup_id, target_storage_id, artifact_path, manifest_path, sha256, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (replica_id, backup_id, target_storage_id, str(destination),
             str(manifest_destination), replica_digest, created_at),
        )
        return {"replica_id": replica_id, "source_backup_id": backup_id,
                "target_storage_id": target_storage_id, "status": "COMPLETED",
                "sha256": replica_digest, "verified": True}

    def restore_to_new_location(self, backup_id: str, destination: str,
                                operation_type: str = "RECOVERY",
                                parent_recovery_id: str = "") -> dict:
        self.verify_backup(backup_id)
        destination_path = Path(destination).expanduser().resolve()
        # Restore is deliberately non-destructive: destination must be new and
        # cannot be the live database or a path inside the backup store.
        live_db = Path(self.database.service.db_path).expanduser().resolve()
        if destination_path == live_db or destination_path == self.root or self.root in destination_path.parents:
            raise ValueError("Restore destination must be isolated from the live database and backup store.")
        if destination_path.exists():
            raise FileExistsError("Restore destination already exists; refusing to overwrite.")
        row = self.database.fetchone(
            "SELECT artifact_path, sha256 FROM backup_artifacts WHERE backup_id = ?",
            (backup_id,),
        )
        destination_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(row["artifact_path"], destination_path)
        digest = self._digest(destination_path)
        if digest != row["sha256"]:
            destination_path.unlink(missing_ok=True)
            raise RuntimeError("Restored copy checksum mismatch.")
        with sqlite3.connect(str(destination_path)) as restored_db:
            check = restored_db.execute("PRAGMA integrity_check").fetchone()
        if not check or check[0] != "ok":
            destination_path.unlink(missing_ok=True)
            raise RuntimeError("Restored database failed SQLite integrity check.")
        recovery_id = f"RCV-{uuid4().hex[:12].upper()}"
        created_at = datetime.now(timezone.utc).isoformat()
        self.database.execute(
            """INSERT INTO recovery_operations
               (recovery_id, source_backup_id, operation_type, parent_recovery_id, restored_path, sha256, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (recovery_id, backup_id, operation_type, parent_recovery_id,
             str(destination_path), digest, created_at),
        )
        return {"recovery_id": recovery_id, "operation_type": operation_type,
                "source_backup_id": backup_id, "restored_path": str(destination_path),
                "verified": True, "live_database_replaced": False, "sha256": digest}
