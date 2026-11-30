"""Google Core offering manager for ai_for_developers."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "ai_for_developers"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
