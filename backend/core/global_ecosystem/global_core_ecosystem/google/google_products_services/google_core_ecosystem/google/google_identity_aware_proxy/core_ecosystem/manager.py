"""Google Core offering manager for google_identity_aware_proxy."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_identity_aware_proxy"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
