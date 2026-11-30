"""Google API offering manager for pub_sub."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "pub_sub"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
