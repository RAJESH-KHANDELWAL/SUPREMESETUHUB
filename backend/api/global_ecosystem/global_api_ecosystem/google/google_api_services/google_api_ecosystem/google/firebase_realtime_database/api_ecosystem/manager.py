"""Google API offering manager for firebase_realtime_database."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "firebase_realtime_database"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
