"""Google API offering manager for cars_with_google_built_in."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "cars_with_google_built_in"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
