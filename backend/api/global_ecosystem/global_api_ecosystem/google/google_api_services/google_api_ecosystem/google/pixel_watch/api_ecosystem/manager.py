"""Google API offering manager for pixel_watch."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "pixel_watch"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
