"""Google Core offering manager for google_batch."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_batch"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
