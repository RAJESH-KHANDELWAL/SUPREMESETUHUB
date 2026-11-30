"""Google Core offering manager for google_text_to_speech."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_text_to_speech"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
