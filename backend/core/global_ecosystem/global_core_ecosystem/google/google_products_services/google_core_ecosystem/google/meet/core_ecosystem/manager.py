"""Google Core offering manager for meet."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "meet"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
