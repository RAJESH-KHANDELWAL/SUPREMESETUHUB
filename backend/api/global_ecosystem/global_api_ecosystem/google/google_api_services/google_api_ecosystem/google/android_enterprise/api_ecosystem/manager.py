"""Google API offering manager for android_enterprise."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "android_enterprise"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
