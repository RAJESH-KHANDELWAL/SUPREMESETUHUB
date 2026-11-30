"""Google Core offering manager for google_agent_platform_vision."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_agent_platform_vision"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
