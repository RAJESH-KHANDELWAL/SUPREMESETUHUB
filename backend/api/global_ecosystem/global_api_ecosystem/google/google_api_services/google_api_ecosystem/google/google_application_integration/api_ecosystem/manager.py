"""Google API offering manager for google_application_integration."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_application_integration"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
