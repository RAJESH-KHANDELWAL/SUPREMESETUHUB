"""Google Core offering manager for google_gke_multi_cloud."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_gke_multi_cloud"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
