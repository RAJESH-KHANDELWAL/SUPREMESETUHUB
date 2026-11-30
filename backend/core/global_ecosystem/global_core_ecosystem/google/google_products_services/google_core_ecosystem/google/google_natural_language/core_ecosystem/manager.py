"""Google Core offering manager for google_natural_language."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_natural_language"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
