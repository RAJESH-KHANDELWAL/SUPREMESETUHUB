"""Google API offering manager for google_telecom_subscriber_insights."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_telecom_subscriber_insights"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
