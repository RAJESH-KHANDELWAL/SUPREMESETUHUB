"""Google Core offering manager for pub_sub."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "pub_sub"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
