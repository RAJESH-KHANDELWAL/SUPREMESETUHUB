"""Google Core offering manager for google_mainframe_assessment_tool."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_mainframe_assessment_tool"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
