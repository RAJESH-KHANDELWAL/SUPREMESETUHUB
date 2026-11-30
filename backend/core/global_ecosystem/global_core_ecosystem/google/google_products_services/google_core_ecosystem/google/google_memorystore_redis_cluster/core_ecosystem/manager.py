"""Google Core offering manager for google_memorystore_redis_cluster."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_memorystore_redis_cluster"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
