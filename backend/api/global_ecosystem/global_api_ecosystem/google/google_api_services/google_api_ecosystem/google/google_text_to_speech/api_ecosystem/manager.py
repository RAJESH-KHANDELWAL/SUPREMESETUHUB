"""Google API offering manager for google_text_to_speech."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_text_to_speech"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
