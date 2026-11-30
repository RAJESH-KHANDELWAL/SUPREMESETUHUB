"""Google Core offering manager for google_error_reporting."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_error_reporting"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
