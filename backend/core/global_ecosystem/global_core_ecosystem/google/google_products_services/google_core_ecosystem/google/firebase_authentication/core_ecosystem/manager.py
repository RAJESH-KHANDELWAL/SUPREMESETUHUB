"""Google Core offering manager for firebase_authentication."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "firebase_authentication"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
