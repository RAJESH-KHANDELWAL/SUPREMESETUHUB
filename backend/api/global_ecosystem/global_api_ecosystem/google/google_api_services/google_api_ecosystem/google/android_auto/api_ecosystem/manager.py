"""Google API offering manager for android_auto."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "android_auto"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
