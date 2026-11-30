"""Google Core offering manager for files_by_google."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "files_by_google"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
