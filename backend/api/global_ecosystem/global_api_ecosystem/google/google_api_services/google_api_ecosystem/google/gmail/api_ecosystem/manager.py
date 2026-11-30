"""Google API offering manager for gmail."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "gmail"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
