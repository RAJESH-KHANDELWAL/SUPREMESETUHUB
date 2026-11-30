"""Google API offering manager for google_access_transparency."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_access_transparency"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
