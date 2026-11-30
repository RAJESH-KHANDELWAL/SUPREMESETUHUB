"""Google Core offering manager for google_memorystore_valkey."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_memorystore_valkey"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
