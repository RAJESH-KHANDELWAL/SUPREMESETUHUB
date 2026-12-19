"""Global rebackup ecosystem manager."""
from backend.rebackup.artifact_service import RebackupArtifactService


def get_manager() -> RebackupArtifactService:
    """Return the physical secondary-copy service."""
    return RebackupArtifactService()
