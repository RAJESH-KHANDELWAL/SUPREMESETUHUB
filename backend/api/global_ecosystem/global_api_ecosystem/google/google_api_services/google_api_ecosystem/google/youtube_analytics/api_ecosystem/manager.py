"""Google API offering manager for youtube_analytics."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "youtube_analytics"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
