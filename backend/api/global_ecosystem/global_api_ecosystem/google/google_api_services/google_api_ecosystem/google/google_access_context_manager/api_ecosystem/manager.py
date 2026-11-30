"""Google API offering manager for google_access_context_manager."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_access_context_manager"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
