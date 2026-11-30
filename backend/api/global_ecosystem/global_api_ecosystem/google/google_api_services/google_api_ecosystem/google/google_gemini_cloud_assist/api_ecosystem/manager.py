"""Google API offering manager for google_gemini_cloud_assist."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_gemini_cloud_assist"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
