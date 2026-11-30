"""Google API offering manager for google_gcloud_cli."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_gcloud_cli"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
