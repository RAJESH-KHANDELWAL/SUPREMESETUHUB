"""Google API offering manager for google_oracle_on_google_cloud."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_oracle_on_google_cloud"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
