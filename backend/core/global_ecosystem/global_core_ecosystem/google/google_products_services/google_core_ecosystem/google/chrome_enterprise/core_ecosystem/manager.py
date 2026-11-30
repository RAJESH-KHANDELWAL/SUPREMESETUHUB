"""Google Core offering manager for chrome_enterprise."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "chrome_enterprise"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
