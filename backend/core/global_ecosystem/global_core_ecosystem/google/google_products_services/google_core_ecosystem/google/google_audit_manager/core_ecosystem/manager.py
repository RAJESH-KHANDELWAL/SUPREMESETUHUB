"""Google Core offering manager for google_audit_manager."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_audit_manager"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
