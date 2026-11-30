"""Google API offering manager for interactive_media_ads."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "interactive_media_ads"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
