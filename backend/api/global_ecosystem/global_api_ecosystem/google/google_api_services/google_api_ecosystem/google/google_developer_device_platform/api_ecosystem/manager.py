"""Google API offering manager for google_developer_device_platform."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_developer_device_platform"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
