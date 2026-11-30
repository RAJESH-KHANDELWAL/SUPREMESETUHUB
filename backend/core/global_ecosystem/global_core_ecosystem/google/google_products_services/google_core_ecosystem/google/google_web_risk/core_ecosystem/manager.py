"""Google Core offering manager for google_web_risk."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_web_risk"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
