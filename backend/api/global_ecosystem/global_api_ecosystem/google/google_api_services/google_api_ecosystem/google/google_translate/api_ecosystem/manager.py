"""Google API offering manager for google_translate."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_translate"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
