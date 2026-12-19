"""Global backup ecosystem manager."""

from backend.backup.service import BackupService


def get_manager() -> BackupService:
    """Return the canonical backup service facade."""
    return BackupService()
