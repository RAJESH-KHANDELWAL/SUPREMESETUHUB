"""Google API offering manager for google_vpc_service_controls."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_vpc_service_controls"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
