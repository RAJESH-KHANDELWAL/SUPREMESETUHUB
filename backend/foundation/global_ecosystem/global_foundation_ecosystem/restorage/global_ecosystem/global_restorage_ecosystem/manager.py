"""Backend RESTORAGE global ecosystem adapter."""
from ... import RestorageFoundationManager

class GlobalRestorageEcosystemManager:
    NAME = "BACKEND RESTORAGE GLOBAL ECOSYSTEM"
    VERSION = "1.1.0"
    COMPONENT_KEY = "restorage"

    def __init__(self, component=None):
        self._component = component or RestorageFoundationManager()

    def get_component(self):
        return self._component

    def contract(self):
        return self._component.contract()

    def health(self):
        component_status = self._component.status()
        valid = component_status.get("status") == "CONTRACT_VALIDATED"
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "ecosystem": "BACKEND_RESTORAGE_ECOSYSTEM",
            "component_key": self.COMPONENT_KEY,
            "component_status": component_status.get("status"),
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "contract": self.contract(),
            "implementation_ready": False,
            "provider_operations_enabled": False,
            "healthy": valid,
        }

def get_manager():
    return GlobalRestorageEcosystemManager(RestorageFoundationManager())
