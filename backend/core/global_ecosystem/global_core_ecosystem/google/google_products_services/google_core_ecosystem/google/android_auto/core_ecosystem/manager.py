"""Google Core offering manager for android_auto."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "android_auto"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
