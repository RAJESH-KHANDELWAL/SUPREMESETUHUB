"""Google Core offering manager for google_certificate_authority_service."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_certificate_authority_service"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
