"""Google Core offering manager for google_video_intelligence."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_video_intelligence"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
