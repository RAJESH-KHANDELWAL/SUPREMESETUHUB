"""Google API offering manager for google_bigtable."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_bigtable"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
