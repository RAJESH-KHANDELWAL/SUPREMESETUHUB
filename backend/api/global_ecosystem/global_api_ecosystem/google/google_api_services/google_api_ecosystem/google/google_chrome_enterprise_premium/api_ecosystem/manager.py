"""Google API offering manager for google_chrome_enterprise_premium."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_chrome_enterprise_premium"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
