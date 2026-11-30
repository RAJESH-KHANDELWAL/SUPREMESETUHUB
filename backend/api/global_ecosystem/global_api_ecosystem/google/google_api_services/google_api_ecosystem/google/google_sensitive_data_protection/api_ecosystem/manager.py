"""Google API offering manager for google_sensitive_data_protection."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_sensitive_data_protection"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
