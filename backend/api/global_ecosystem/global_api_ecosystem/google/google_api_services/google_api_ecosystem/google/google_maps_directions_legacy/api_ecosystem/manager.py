"""Google API offering manager for google_maps_directions_legacy."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_maps_directions_legacy"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
