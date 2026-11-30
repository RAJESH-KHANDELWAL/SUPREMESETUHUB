"""Google API offering manager for google_cloud_profiler."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_cloud_profiler"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
