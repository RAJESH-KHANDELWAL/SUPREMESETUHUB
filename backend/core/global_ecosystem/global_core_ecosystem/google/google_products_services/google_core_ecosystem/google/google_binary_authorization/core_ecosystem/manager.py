"""Google Core offering manager for google_binary_authorization."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_binary_authorization"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
