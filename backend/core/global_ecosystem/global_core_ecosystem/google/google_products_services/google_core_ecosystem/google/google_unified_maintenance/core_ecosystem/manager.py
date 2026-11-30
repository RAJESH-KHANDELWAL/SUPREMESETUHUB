"""Google Core offering manager for google_unified_maintenance."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_unified_maintenance"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
