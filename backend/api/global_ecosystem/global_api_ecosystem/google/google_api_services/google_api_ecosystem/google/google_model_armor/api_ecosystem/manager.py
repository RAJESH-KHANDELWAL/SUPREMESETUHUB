"""Google API offering manager for google_model_armor."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_model_armor"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
