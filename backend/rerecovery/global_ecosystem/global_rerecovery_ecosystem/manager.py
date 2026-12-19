"""Global rerecovery ecosystem manager."""
from backend.rerecovery.service import RerecoveryService


def get_manager() -> RerecoveryService:
    """Return the linked second-stage recovery service."""
    return RerecoveryService()
