"""Google Core offering manager for google_enterprise_knowledge_graph."""
from ...core_runtime import GoogleCoreOfferingManager

OFFERING_ID = "google_enterprise_knowledge_graph"


def get_manager() -> GoogleCoreOfferingManager:
    return GoogleCoreOfferingManager(OFFERING_ID)


__all__ = ["OFFERING_ID", "get_manager"]
