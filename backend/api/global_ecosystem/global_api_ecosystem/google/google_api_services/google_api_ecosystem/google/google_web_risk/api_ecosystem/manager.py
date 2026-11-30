"""Google API offering manager for google_web_risk."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_web_risk"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
