"""Google Core offering manager for android_tv."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "android_tv"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
