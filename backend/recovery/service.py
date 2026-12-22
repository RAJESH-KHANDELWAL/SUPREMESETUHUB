"""Non-destructive recovery into a new isolated destination."""
from backend.backup.artifact_service import BackupArtifactService


class RecoveryService:
    def __init__(self, artifact_service: BackupArtifactService | None = None):
        self.artifacts = artifact_service or BackupArtifactService()

    def restore_to_new_location(self, backup_id: str, destination: str) -> dict:
        return self.artifacts.restore_to_new_location(
            backup_id, destination, operation_type="RECOVERY"
        )


__all__ = ["RecoveryService"]
