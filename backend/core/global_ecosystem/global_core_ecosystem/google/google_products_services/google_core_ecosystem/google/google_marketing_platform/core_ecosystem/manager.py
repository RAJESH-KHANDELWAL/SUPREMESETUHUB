"""Google Core offering manager for google_marketing_platform."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_marketing_platform"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
