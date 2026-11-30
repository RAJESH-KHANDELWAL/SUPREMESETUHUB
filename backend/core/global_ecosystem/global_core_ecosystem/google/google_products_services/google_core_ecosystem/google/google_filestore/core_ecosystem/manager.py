"""Google Core offering manager for google_filestore."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_filestore"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
