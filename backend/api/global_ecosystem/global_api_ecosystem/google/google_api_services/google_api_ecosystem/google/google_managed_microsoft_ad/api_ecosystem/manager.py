"""Google API offering manager for google_managed_microsoft_ad."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_managed_microsoft_ad"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
