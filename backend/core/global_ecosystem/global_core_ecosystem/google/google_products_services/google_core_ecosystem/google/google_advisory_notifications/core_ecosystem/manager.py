"""Google Core offering manager for google_advisory_notifications."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_advisory_notifications"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
