"""Google Core offering manager for photos."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "photos"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
