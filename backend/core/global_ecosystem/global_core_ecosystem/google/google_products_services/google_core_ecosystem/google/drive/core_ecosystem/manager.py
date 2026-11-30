"""Google Core offering manager for drive."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "drive"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
