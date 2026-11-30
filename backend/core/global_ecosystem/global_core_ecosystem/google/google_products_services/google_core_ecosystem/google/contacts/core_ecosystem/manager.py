"""Google Core offering manager for contacts."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "contacts"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
