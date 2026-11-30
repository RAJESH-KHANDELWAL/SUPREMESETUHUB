"""Google API offering manager for google_enterprise_knowledge_graph."""
from ...api_runtime import GoogleAPIOfferingManager

OFFERING_ID = "google_enterprise_knowledge_graph"


def get_manager() -> GoogleAPIOfferingManager:
    return GoogleAPIOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
