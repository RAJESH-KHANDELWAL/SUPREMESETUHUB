"""Google Core offering manager for google_cloud_data_fusion."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_cloud_data_fusion"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
