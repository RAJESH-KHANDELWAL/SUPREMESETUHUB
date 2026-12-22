"""Physical secondary-copy operations backed by the canonical artifact service."""
from backend.backup.artifact_service import BackupArtifactService


class RebackupArtifactService:
    def __init__(self, artifact_service: BackupArtifactService | None = None):
        self.artifacts = artifact_service or BackupArtifactService()

    def create_secondary_copy(self, backup_id: str, target_storage_id: str) -> dict:
        return self.artifacts.create_secondary_copy(backup_id, target_storage_id)


__all__ = ["RebackupArtifactService"]
