"""Google API offering manager for fitbit."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "fitbit"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
