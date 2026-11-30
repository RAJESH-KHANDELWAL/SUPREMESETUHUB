"""Google Core offering manager for demand_gen."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "demand_gen"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
