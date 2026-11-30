"""Google API offering manager for google_firestore_mongodb_compatibility."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_firestore_mongodb_compatibility"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
