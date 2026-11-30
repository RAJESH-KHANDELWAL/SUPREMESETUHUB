"""Google Core offering manager for google_vision_product_search."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_vision_product_search"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
