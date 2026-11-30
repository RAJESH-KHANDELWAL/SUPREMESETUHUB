"""Google API offering manager for files_by_google."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "files_by_google"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
