"""Google API offering manager for google_appsheet."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_appsheet"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
