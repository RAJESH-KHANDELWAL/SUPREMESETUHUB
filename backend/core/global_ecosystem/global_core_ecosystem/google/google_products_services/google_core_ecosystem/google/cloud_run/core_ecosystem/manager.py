"""Google Core offering manager for cloud_run."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "cloud_run"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
