"""Google API offering manager for google_memorystore_redis_cluster."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_memorystore_redis_cluster"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
