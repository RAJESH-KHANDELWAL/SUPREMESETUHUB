"""Google API offering manager for google_maps_time_zone."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_maps_time_zone"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
