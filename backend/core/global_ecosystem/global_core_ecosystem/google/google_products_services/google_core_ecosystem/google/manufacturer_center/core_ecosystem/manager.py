"""Google Core offering manager for manufacturer_center."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "manufacturer_center"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
