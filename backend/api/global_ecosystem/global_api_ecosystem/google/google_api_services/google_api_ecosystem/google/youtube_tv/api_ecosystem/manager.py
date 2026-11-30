"""Google API offering manager for youtube_tv."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "youtube_tv"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
