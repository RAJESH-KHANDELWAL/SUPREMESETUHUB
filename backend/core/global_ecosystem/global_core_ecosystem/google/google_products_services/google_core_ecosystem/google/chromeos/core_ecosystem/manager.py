"""Google Core offering manager for chromeos."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "chromeos"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
