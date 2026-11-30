"""Google API offering manager for demand_gen."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "demand_gen"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
