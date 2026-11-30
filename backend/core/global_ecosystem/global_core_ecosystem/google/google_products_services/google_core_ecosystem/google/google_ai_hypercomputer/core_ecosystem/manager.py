"""Google Core offering manager for google_ai_hypercomputer."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_ai_hypercomputer"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
