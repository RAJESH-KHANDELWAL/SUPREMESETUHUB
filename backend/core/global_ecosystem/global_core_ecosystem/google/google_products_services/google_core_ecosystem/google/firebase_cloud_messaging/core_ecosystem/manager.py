"""Google Core offering manager for firebase_cloud_messaging."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "firebase_cloud_messaging"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
