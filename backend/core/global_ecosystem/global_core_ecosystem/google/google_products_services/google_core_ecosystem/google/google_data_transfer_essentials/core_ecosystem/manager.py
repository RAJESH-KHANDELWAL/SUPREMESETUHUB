"""Google Core offering manager for google_data_transfer_essentials."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_data_transfer_essentials"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
