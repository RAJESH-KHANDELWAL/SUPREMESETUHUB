"""Google Core offering manager for google_config_controller."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_config_controller"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
