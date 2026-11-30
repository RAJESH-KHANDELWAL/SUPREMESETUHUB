"""Google API offering manager for google_network_service_tiers."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_network_service_tiers"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
