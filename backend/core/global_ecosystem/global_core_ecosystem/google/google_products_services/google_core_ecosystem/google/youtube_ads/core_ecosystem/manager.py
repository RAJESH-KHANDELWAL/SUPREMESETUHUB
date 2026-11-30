"""Google Core offering manager for youtube_ads."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "youtube_ads"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
