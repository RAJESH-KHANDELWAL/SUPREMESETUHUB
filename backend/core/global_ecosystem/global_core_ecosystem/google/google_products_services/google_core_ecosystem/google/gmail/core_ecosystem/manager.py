"""Google Core offering manager for gmail."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "gmail"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
