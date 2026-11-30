"""Google Core offering manager for firebase_crashlytics."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "firebase_crashlytics"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
