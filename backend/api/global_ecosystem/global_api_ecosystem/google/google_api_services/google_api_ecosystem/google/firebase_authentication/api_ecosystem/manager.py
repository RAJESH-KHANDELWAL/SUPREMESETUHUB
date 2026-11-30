"""Google API offering manager for firebase_authentication."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "firebase_authentication"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
