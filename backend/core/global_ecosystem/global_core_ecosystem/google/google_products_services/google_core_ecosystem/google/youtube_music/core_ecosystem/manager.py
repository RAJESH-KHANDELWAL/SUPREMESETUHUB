"""Google Core offering manager for youtube_music."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "youtube_music"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
