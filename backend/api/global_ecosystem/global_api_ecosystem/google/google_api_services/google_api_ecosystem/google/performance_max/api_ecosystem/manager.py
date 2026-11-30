"""Google API offering manager for performance_max."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "performance_max"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
