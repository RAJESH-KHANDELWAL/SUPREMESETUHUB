"""Google Core offering manager for google_migrate_to_vms."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_migrate_to_vms"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
