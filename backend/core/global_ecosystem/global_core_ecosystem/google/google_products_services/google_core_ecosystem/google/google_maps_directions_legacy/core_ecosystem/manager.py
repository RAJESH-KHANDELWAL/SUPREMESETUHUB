"""Google Core offering manager for google_maps_directions_legacy."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_maps_directions_legacy"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
