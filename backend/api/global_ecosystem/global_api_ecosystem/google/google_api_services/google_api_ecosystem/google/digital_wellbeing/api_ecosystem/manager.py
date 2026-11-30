"""Google API offering manager for digital_wellbeing."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "digital_wellbeing"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
