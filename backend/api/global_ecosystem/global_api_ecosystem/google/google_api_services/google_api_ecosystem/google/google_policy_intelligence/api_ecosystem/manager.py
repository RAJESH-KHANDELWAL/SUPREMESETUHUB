"""Google API offering manager for google_policy_intelligence."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_policy_intelligence"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
