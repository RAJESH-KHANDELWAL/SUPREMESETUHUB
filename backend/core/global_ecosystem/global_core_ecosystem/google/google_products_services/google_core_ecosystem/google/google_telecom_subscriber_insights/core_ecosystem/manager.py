"""Google Core offering manager for google_telecom_subscriber_insights."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_telecom_subscriber_insights"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
