"""Google Core offering manager for google_live_stream_api."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_live_stream_api"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
