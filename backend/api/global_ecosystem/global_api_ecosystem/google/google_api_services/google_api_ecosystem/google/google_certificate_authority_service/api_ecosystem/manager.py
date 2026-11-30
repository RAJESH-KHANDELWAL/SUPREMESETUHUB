"""Google API offering manager for google_certificate_authority_service."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_certificate_authority_service"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
