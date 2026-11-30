"""Google Core offering manager for google_network_intelligence_center."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_network_intelligence_center"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
