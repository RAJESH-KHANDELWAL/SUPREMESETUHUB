"""Google Core offering manager for google_vpc_service_controls."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_vpc_service_controls"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
