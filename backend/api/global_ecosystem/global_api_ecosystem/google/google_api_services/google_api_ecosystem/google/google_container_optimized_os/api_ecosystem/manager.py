"""Google API offering manager for google_container_optimized_os."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_container_optimized_os"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
