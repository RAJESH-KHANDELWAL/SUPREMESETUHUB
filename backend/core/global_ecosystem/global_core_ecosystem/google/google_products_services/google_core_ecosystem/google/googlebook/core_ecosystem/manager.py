"""Google Core offering manager for googlebook."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "googlebook"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
