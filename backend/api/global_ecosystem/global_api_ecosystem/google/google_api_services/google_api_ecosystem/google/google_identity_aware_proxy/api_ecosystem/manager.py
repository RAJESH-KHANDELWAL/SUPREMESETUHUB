"""Google API offering manager for google_identity_aware_proxy."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_identity_aware_proxy"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
