"""Google Core offering manager for google_fi_wireless."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_fi_wireless"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
