"""Google Core offering manager for shopping_ads."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "shopping_ads"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
