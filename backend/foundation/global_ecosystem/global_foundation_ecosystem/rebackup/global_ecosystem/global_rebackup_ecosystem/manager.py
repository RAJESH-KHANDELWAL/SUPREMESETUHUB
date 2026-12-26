"""Global Rebackup ecosystem contract adapter."""
from ... import RebackupFoundationManager


class GlobalRebackupEcosystemManager:
    NAME = "GLOBAL REBACKUP ECOSYSTEM"
    VERSION = "1.1.0"
    COMPONENT_KEY = "rebackup"

    def __init__(self, component=None):
        self._component = component or RebackupFoundationManager()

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
            "ecosystem": "GLOBAL_REBACKUP_ECOSYSTEM",
            "component_key": self.COMPONENT_KEY,
            "component_status": component_status.get("status"),
            "contract": component_status.get("contract"),
            "implementation_ready": False,
            "provider_operations_enabled": False,
            "healthy": healthy,
        }


def get_manager():
    return GlobalRebackupEcosystemManager(RebackupFoundationManager())
