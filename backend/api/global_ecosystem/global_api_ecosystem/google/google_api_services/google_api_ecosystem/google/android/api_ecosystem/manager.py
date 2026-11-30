"""Google API offering manager for android."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "android"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
