"""Google API offering manager for google_vision_product_search."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_vision_product_search"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
