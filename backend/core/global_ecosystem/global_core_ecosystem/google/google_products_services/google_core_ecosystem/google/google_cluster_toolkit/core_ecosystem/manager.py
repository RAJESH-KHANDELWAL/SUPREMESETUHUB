"""Google Core offering manager for google_cluster_toolkit."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_cluster_toolkit"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
