"""Google Core offering manager for firebase_realtime_database."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "firebase_realtime_database"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
