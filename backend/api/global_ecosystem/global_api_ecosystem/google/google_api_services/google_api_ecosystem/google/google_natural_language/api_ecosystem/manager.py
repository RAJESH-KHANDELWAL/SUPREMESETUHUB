"""Google API offering manager for google_natural_language."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_natural_language"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
