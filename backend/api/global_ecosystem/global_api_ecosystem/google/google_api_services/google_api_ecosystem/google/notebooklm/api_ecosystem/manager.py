"""Google API offering manager for notebooklm."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "notebooklm"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
