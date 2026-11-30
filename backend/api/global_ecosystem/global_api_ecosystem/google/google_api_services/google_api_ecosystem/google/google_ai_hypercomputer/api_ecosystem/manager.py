"""Google API offering manager for google_ai_hypercomputer."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_ai_hypercomputer"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
