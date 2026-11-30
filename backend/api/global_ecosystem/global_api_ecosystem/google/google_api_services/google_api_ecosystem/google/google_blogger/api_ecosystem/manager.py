"""Google API offering manager for google_blogger."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_blogger"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
