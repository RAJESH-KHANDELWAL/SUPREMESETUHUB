"""Google Core offering manager for google_spectrum_access_system."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_spectrum_access_system"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
