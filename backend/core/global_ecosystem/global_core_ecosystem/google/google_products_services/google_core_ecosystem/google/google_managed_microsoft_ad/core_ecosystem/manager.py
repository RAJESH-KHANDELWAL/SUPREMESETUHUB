"""Google Core offering manager for google_managed_microsoft_ad."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_managed_microsoft_ad"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
