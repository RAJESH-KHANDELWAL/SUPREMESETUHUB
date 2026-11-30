"""Google API offering manager for google_street_view."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_street_view"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
