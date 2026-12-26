"""Global adapter integrating the Backend RERECOVERY Foundation contract."""
from ... import RerecoveryFoundationManager


class GlobalRerecoveryEcosystemManager:
    NAME = "GLOBAL RERECOVERY ECOSYSTEM"
    VERSION = "1.1.0"
    COMPONENT_KEY = "rerecovery"

    def __init__(self, component=None):
        self._component = component or RerecoveryFoundationManager()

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
            "ecosystem": "GLOBAL_RERECOVERY_ECOSYSTEM",
            "component_key": self.COMPONENT_KEY,
            "component_status": component_status.get("status"),
            "contract": self.contract(),
            "implementation_ready": False,
            "provider_operations_enabled": False,
            "healthy": healthy,
        }


def get_manager():
    return GlobalRerecoveryEcosystemManager(RerecoveryFoundationManager())
