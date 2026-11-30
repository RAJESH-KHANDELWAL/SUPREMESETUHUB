"""Google API offering manager for firebase_performance."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "firebase_performance"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
