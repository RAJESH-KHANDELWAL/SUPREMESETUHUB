"""Google Core offering manager for interactive_media_ads."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "interactive_media_ads"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
