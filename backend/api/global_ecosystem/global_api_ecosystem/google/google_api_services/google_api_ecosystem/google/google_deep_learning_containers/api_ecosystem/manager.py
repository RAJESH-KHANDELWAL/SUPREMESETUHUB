"""Google API offering manager for google_deep_learning_containers."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_deep_learning_containers"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
