"""Google API offering manager for google_artifact_registry."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_artifact_registry"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
