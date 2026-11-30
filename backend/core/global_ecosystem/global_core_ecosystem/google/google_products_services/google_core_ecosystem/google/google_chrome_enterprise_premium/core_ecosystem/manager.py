"""Google Core offering manager for google_chrome_enterprise_premium."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_chrome_enterprise_premium"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
