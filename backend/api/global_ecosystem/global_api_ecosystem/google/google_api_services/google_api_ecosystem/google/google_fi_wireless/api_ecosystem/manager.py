"""Google API offering manager for google_fi_wireless."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_fi_wireless"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
