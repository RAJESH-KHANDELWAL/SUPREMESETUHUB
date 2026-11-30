"""Google Core offering manager for cars_with_google_built_in."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "cars_with_google_built_in"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
