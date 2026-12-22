"""Explicit second-stage recovery; never overwrites an earlier restore."""
from backend.backup.artifact_service import BackupArtifactService
from backend.database.controller import DatabaseController


class RerecoveryService:
    def __init__(self, artifact_service: BackupArtifactService | None = None,
                 database: DatabaseController | None = None):
        self.artifacts = artifact_service or BackupArtifactService()
        self.database = database or self.artifacts.database

    def restore_again(self, backup_id: str, parent_recovery_id: str,
                      destination: str) -> dict:
        parent = self.database.fetchone(
            "SELECT recovery_id, source_backup_id FROM recovery_operations WHERE recovery_id = ?",
            (parent_recovery_id,),
        )
        if parent is None:
            raise ValueError("A valid earlier recovery operation is required.")
        if parent["source_backup_id"] != backup_id:
            raise ValueError("Second recovery must use the same source backup as its parent recovery.")
        return self.artifacts.restore_to_new_location(
            backup_id, destination, operation_type="RERECOVERY",
            parent_recovery_id=parent_recovery_id,
        )


__all__ = ["RerecoveryService"]
