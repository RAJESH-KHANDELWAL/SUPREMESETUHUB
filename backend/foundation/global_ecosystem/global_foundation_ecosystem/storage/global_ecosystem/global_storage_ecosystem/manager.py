"""Global adapter integrating the STORAGE Foundation component."""
from ... import StorageFoundationManager

class GlobalStorageEcosystemManager:
    NAME = "GLOBAL STORAGE ECOSYSTEM"
    VERSION = "1.0.0"
    COMPONENT_KEY = "storage"

    def __init__(self, component=None):
        self._component = component or StorageFoundationManager()

    def get_component(self):
        return self._component

    def contract(self):
        return self._component.contract()

    def health(self):
        component_status = self._component.status()
        healthy = component_status.get("status") == "STRUCTURE_READY"
        return {"name": self.NAME, "version": self.VERSION, "ecosystem": "GLOBAL_STORAGE_ECOSYSTEM", "component_key": self.COMPONENT_KEY, "component_status": component_status.get("status"), "contract": self.contract(), "implementation_ready": False, "provider_operations_enabled": False, "healthy": healthy}


def get_manager():
    return GlobalStorageEcosystemManager(StorageFoundationManager())
