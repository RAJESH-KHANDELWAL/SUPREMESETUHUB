"""Google Core offering manager for pixel_buds."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "pixel_buds"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
