"""Google Core offering manager for google_gemini_cloud_assist."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_gemini_cloud_assist"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
