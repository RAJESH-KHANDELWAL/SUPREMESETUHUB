"""Google Core offering manager for google_gcloud_cli."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_gcloud_cli"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
