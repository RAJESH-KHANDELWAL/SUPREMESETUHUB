"""Google Core offering manager for google_workspace_marketplace."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_workspace_marketplace"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
