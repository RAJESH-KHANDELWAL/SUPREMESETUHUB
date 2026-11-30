"""Google Core offering manager for docs."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "docs"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
