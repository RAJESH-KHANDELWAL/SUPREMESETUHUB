"""Google Core offering manager for google_policy_controller."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_policy_controller"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
