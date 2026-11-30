"""Google Core offering manager for google_spanner."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_spanner"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
