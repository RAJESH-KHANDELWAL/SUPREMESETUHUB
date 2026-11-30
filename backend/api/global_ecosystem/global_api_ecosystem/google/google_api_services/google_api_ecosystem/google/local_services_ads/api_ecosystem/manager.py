"""Google API offering manager for local_services_ads."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "local_services_ads"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
