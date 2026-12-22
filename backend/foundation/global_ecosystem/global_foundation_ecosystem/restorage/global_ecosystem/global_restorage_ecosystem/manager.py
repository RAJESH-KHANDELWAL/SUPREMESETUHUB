"""Global adapter integrating the RESTORAGE Foundation component."""
from ... import RestorageFoundationManager

class GlobalRestorageEcosystemManager:
    NAME = "GLOBAL RESTORAGE ECOSYSTEM"
    VERSION = "1.0.0"
    COMPONENT_KEY = "restorage"

    def __init__(self, component=None):
        self._component = component or RestorageFoundationManager()

    def get_component(self):
        return self._component

    def contract(self):
        return self._component.contract()

    def health(self):
        component_status = self._component.status()
        healthy = component_status.get("status") == "STRUCTURE_READY"
        return {"name": self.NAME, "version": self.VERSION, "ecosystem": "GLOBAL_RESTORAGE_ECOSYSTEM", "component_key": self.COMPONENT_KEY, "component_status": component_status.get("status"), "contract": self.contract(), "implementation_ready": False, "provider_operations_enabled": False, "healthy": healthy}


def get_manager():
    return GlobalRestorageEcosystemManager(RestorageFoundationManager())
