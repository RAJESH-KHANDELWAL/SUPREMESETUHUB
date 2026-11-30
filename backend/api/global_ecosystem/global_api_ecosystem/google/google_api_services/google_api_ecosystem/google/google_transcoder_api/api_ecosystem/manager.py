"""Google API offering manager for google_transcoder_api."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_transcoder_api"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
