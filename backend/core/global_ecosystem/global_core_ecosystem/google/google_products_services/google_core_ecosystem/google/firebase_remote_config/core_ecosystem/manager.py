"""Google Core offering manager for firebase_remote_config."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "firebase_remote_config"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
