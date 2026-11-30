"""Google Core offering manager for google_art_and_culture."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_art_and_culture"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
