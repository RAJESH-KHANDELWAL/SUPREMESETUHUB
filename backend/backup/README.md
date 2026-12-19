# Backend Backup

Canonical backend entry point for physical SQLite database backups.

- Artifact service: `backend/backup/artifact_service.py`
- Service facade: `backend/backup/service.py`
- Global ecosystem: `backend/backup/global_ecosystem/global_backup_ecosystem/`
- Shared infrastructure metadata service: `backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/backup/`

Set `SUPREME_BACKUP_ROOT` to an approved persistent directory and register a storage record whose status is `ACTIVE` or `READY`. `BackupArtifactService.create_database_backup(name, storage_id)` creates an SQLite online snapshot, runs `PRAGMA integrity_check`, writes a SHA-256 manifest, and records the physical artifact.

**Security boundary:** artifacts are currently unencrypted (`encrypted: false`). Do not use this local adapter for sensitive production backups until an approved encryption/key-management adapter, access controls, off-host storage, retention enforcement, and restore drills are implemented and verified. A local directory is not an independent disaster-recovery location.
