"""Google Core offering manager for google_deep_learning_vm."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_deep_learning_vm"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
