"""Google API offering manager for google_data_transfer_essentials."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_data_transfer_essentials"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
