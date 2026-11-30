"""Google Core offering manager for google_firestore_mongodb_compatibility."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_firestore_mongodb_compatibility"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
