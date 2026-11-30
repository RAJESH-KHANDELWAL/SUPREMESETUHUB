"""Google Core offering manager for pixel_watch."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "pixel_watch"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
