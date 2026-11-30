"""Google API offering manager for google_gke_multi_cloud."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_gke_multi_cloud"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
