"""Global backup ecosystem manager."""
from backend.backup.artifact_service import BackupArtifactService


def get_manager() -> BackupArtifactService:
    """Return the physical SQLite backup and verification service."""
    return BackupArtifactService()
