"""Google API offering manager for google_art_and_culture."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_art_and_culture"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
