"""Google Core offering manager for search_ads."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "search_ads"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
