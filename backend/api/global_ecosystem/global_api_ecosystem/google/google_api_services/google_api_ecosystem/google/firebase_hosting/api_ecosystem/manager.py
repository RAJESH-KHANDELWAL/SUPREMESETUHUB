"""Google API offering manager for firebase_hosting."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "firebase_hosting"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
