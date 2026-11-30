"""Google API offering manager for firebase_cloud_messaging."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "firebase_cloud_messaging"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
