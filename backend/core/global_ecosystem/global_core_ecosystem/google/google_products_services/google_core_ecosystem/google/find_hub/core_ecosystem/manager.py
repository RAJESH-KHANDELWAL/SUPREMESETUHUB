"""Google Core offering manager for find_hub."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "find_hub"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
