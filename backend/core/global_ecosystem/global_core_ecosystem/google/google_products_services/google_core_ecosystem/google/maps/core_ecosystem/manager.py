"""Google Core offering manager for maps."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "maps"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
