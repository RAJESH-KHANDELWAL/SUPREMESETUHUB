"""Google Core offering manager for google_lakehouse."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_lakehouse"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
