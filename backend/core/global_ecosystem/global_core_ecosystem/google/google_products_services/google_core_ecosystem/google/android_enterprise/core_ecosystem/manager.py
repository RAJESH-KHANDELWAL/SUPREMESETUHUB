"""Google Core offering manager for android_enterprise."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "android_enterprise"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
