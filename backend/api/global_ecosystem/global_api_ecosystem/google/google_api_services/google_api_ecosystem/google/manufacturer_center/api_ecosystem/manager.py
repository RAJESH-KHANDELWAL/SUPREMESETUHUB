"""Google API offering manager for manufacturer_center."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "manufacturer_center"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
