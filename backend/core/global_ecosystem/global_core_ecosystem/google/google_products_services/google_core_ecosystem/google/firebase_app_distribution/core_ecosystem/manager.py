"""Google Core offering manager for firebase_app_distribution."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "firebase_app_distribution"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
