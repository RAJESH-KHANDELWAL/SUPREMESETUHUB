"""Google API offering manager for google_vm_manager."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_vm_manager"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
