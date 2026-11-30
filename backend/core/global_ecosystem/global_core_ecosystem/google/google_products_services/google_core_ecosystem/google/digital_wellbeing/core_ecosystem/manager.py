"""Google Core offering manager for digital_wellbeing."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "digital_wellbeing"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
