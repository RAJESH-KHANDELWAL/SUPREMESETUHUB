"""Google Core offering manager for fitbit."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "fitbit"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
