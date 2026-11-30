"""Google API offering manager for vertex_ai."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "vertex_ai"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
