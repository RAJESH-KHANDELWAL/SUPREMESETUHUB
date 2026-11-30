"""Google Core offering manager for google_access_transparency."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_access_transparency"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
