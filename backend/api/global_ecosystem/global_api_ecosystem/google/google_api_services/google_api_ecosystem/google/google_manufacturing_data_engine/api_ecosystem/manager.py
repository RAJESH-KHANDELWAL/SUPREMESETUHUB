"""Google API offering manager for google_manufacturing_data_engine."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_manufacturing_data_engine"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
