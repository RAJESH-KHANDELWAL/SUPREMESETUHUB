"""Google Core offering manager for google_orchestration_pipelines."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_orchestration_pipelines"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
