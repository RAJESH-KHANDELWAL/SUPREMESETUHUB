"""Google Core offering manager for google_oracle_on_google_cloud."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_oracle_on_google_cloud"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
