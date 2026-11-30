"""Google API offering manager for google_play_services."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_play_services"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
