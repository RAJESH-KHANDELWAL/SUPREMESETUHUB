"""Google Core offering manager for google_manufacturing_data_engine."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_manufacturing_data_engine"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
