"""Google Core offering manager for google_api_gateway."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_api_gateway"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
