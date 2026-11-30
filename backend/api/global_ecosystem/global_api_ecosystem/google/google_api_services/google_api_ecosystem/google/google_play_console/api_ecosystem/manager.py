"""Google API offering manager for google_play_console."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_play_console"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
