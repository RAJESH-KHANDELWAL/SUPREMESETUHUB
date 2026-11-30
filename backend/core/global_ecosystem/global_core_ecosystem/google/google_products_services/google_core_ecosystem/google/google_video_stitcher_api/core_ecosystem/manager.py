"""Google Core offering manager for google_video_stitcher_api."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_video_stitcher_api"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
