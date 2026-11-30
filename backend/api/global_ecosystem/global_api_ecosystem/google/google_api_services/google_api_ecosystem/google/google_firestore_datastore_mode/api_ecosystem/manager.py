"""Google API offering manager for google_firestore_datastore_mode."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_firestore_datastore_mode"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
