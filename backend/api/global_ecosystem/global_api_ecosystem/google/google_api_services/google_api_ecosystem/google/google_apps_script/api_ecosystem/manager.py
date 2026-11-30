"""Google API offering manager for google_apps_script."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_apps_script"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
