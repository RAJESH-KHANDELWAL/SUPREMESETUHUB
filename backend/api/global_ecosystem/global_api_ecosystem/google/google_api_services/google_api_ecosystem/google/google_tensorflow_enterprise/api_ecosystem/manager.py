"""Google API offering manager for google_tensorflow_enterprise."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_tensorflow_enterprise"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
