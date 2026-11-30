"""Google Core offering manager for google_maps_time_zone."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_maps_time_zone"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
