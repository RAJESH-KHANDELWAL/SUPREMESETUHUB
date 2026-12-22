"""Global recovery ecosystem manager."""
from backend.recovery.service import RecoveryService


def get_manager() -> RecoveryService:
    """Return the non-destructive, integrity-verified recovery service."""
    return RecoveryService()
