"""Global Operating System ecosystem contract adapter."""
from ... import OSFoundationManager


class GlobalOperatingSystemEcosystemManager:
    NAME = "GLOBAL OPERATING SYSTEM ECOSYSTEM"
    VERSION = "1.1.0"
    COMPONENT_KEY = "operating_system"

    def __init__(self, component=None):
        self._component = component or OSFoundationManager()

    def get_component(self):
        return self._component

    def contract(self):
        return self._component.contract()

    def health(self):
        status = self._component.status()
        healthy = status.get("status") == "CONTRACT_VALIDATED"
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "ecosystem": "GLOBAL_OPERATING_SYSTEM_ECOSYSTEM",
            "component_key": self.COMPONENT_KEY,
            "component_status": status.get("status"),
            "contract": status.get("contract"),
            "implementation_ready": False,
            "provider_operations_enabled": False,
            "healthy": healthy,
        }


def get_manager():
    return GlobalOperatingSystemEcosystemManager(OSFoundationManager())


GlobalOSEcosystemManager = GlobalOperatingSystemEcosystemManager
