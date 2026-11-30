"""Google API offering manager for google_memorystore_valkey."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_memorystore_valkey"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
