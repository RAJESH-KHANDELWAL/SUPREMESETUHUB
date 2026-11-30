"""Google Core offering manager for look_studio."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "look_studio"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
