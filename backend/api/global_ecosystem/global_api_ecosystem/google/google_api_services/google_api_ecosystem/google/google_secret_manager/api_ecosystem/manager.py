"""Google API offering manager for google_secret_manager."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_secret_manager"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
