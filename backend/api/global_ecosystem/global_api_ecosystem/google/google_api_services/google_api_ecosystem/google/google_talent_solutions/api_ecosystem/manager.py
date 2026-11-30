"""Google API offering manager for google_talent_solutions."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_talent_solutions"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
