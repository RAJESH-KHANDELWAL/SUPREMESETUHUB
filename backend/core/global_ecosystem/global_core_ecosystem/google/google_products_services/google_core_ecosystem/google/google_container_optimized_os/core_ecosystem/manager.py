"""Google Core offering manager for google_container_optimized_os."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_container_optimized_os"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
