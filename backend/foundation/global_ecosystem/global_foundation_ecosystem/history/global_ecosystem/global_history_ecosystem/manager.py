"""Global History ecosystem adapter with contract-aware health status."""
from ... import HistoryFoundationManager


class GlobalHistoryEcosystemManager:
    NAME = "GLOBAL HISTORY ECOSYSTEM"
    VERSION = "1.1.0"
    COMPONENT_KEY = "history"

    def __init__(self, component=None):
        self._component = component or HistoryFoundationManager()

    def get_component(self):
        return self._component

    def contract(self):
        return self._component.contract()

    def health(self):
        try:
            component_status = self._component.status()
            valid = component_status.get("status") == "CONTRACT_VALIDATED"
            return {
                "name": self.NAME,
                "version": self.VERSION,
                "ecosystem": "GLOBAL_HISTORY_ECOSYSTEM",
                "component_key": self.COMPONENT_KEY,
                "component_status": component_status.get("status"),
                "contract": self.contract(),
                "contract_valid": valid,
                "implementation_ready": False,
                "provider_operations_enabled": False,
                "healthy": valid,
            }
        except (FileNotFoundError, ValueError, OSError) as exc:
            return {
                "name": self.NAME,
                "version": self.VERSION,
                "ecosystem": "GLOBAL_HISTORY_ECOSYSTEM",
                "component_key": self.COMPONENT_KEY,
                "component_status": "INCOMPLETE",
                "contract": self.contract(),
                "contract_valid": False,
                "implementation_ready": False,
                "provider_operations_enabled": False,
                "healthy": False,
                "error": str(exc),
            }

    def status(self):
        result = self.health()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if result["healthy"] else "INCOMPLETE",
            "ecosystem": "GLOBAL_HISTORY_ECOSYSTEM",
            "component_key": self.COMPONENT_KEY,
            "component_status": result["component_status"],
            "contract_valid": result["contract_valid"],
            "implementation_ready": False,
            "provider_operations_enabled": False,
            "healthy": result["healthy"],
        }


def get_manager():
    return GlobalHistoryEcosystemManager(HistoryFoundationManager())
