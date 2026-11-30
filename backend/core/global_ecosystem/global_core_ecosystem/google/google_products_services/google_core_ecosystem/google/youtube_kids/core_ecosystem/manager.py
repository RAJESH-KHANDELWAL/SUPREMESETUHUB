"""Google Core offering manager for youtube_kids."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "youtube_kids"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
