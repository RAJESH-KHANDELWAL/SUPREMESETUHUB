"""Google API offering manager for look_studio."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "look_studio"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
