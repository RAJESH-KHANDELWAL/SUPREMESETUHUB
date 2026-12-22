"""Global adapter integrating the HISTORY Foundation component."""
from ... import HistoryFoundationManager

class GlobalHistoryEcosystemManager:
    NAME = "GLOBAL HISTORY ECOSYSTEM"
    VERSION = "1.0.0"
    COMPONENT_KEY = "history"

    def __init__(self, component=None):
        self._component = component or HistoryFoundationManager()

    def get_component(self):
        return self._component

    def contract(self):
        return self._component.contract()

    def health(self):
        component_status = self._component.status()
        healthy = component_status.get("status") == "STRUCTURE_READY"
        return {"name": self.NAME, "version": self.VERSION, "ecosystem": "GLOBAL_HISTORY_ECOSYSTEM", "component_key": self.COMPONENT_KEY, "component_status": component_status.get("status"), "contract": self.contract(), "implementation_ready": False, "provider_operations_enabled": False, "healthy": healthy}


def get_manager():
    return GlobalHistoryEcosystemManager(HistoryFoundationManager())
