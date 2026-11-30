"""Google Core offering manager for pixel_for_business."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "pixel_for_business"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
