"""Google API offering manager for google_cloud_service_mesh."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_cloud_service_mesh"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
