"""Google Core offering manager for google_capacity_planner."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_capacity_planner"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
