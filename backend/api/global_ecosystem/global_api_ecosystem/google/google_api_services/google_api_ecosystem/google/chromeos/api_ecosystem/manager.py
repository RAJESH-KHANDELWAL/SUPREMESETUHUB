"""Google API offering manager for chromeos."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "chromeos"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
