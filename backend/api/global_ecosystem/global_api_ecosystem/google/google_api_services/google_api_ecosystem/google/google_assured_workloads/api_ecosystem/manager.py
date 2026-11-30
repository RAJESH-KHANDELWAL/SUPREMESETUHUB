"""Google API offering manager for google_assured_workloads."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_assured_workloads"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
