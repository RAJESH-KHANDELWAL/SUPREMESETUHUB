"""Google API offering manager for google_mainframe_assessment_tool."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_mainframe_assessment_tool"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
