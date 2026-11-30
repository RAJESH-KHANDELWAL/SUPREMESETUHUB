"""Google API offering manager for google_network_intelligence_center."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_network_intelligence_center"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
