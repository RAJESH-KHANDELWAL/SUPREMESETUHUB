"""Google API offering manager for pixel_buds."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "pixel_buds"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
