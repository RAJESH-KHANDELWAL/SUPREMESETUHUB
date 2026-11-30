"""Google API offering manager for cloud_sql."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "cloud_sql"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
