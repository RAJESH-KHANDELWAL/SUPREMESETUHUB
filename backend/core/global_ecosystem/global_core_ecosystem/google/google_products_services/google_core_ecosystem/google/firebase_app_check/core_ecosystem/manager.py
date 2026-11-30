"""Google Core offering manager for firebase_app_check."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "firebase_app_check"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
