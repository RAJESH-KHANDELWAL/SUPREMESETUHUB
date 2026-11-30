"""Google API offering manager for google_spectrum_access_system."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_spectrum_access_system"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
