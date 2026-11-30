"""Google API offering manager for looker."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "looker"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
