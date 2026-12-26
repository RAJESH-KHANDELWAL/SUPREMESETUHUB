"""Backend adapter for the REDATABASE Foundation component."""
from ... import RedatabaseFoundationManager


class GlobalRedatabaseEcosystemManager:
    NAME = "BACKEND REDATABASE GLOBAL ECOSYSTEM"
    VERSION = "1.1.0"
    COMPONENT_KEY = "redatabase"

    def __init__(self, component=None):
        self._component = component or RedatabaseFoundationManager()

    def get_component(self):
        return self._component

    def contract(self):
        return self._component.contract()

    def health(self):
        component_status = self._component.status()
        healthy = component_status.get("status") == "CONTRACT_VALIDATED"
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "ecosystem": "BACKEND_REDATABASE_GLOBAL_ECOSYSTEM",
            "component_key": self.COMPONENT_KEY,
            "component_status": component_status.get("status"),
            "contract": self.contract(),
            "implementation_ready": False,
            "provider_operations_enabled": False,
            "healthy": healthy,
        }


def get_manager():
    return GlobalRedatabaseEcosystemManager(RedatabaseFoundationManager())
