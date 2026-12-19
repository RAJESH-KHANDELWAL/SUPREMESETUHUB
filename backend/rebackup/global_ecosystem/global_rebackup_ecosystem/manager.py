"""Global rebackup ecosystem manager."""

from backend.rebackup.service import RebackupService


def get_manager() -> RebackupService:
    """Return the canonical metadata-only rebackup planning service."""
    return RebackupService()
