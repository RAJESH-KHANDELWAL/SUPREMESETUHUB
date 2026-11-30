"""Google Core offering manager for performance_max."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "performance_max"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
