"""Google API offering manager for calendar."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "calendar"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
