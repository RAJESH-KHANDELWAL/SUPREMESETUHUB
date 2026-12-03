"""Stable manager matching the Google API ecosystem entry-point pattern."""
from .orchestrator import GlobalIndividualAPIOrchestrator
from .service import GlobalIndividualAPIService

class GlobalIndividualAPIManager:
    NAME = "GLOBAL INDIVIDUAL API ECOSYSTEM"
    ECOSYSTEM_ID = "GLOBAL-INDIVIDUAL-API-ECOSYSTEM"

    def __init__(self):
        self._orchestrator = GlobalIndividualAPIOrchestrator()
        self._service = GlobalIndividualAPIService()

    def status(self):
        return self._service.status()

    def health(self):
        return self._orchestrator.health()

    def list_modules(self):
        return self._orchestrator.modules()

    def get_module(self, module_id: str):
        return self._orchestrator.get_module(module_id)

def get_manager():
    return GlobalIndividualAPIManager()

__all__ = ["GlobalIndividualAPIManager", "get_manager"]
