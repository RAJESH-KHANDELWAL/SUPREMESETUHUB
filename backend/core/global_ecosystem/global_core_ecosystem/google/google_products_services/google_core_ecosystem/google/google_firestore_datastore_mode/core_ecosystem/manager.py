"""Google Core offering manager for google_firestore_datastore_mode."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_firestore_datastore_mode"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
