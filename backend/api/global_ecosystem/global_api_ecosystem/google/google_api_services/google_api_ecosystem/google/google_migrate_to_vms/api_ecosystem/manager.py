"""Google API offering manager for google_migrate_to_vms."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_migrate_to_vms"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
