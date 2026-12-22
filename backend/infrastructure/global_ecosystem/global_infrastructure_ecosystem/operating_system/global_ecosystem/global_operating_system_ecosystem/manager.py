"""Global Operating System Infrastructure ecosystem adapter."""
from ...manager import OSInfrastructureManager


class GlobalOSEcosystemManager:
    NAME = "GLOBAL OPERATING SYSTEM ECOSYSTEM"
    VERSION = "1.0.0"

    def __init__(self, component=None):
        self.component = component or OSInfrastructureManager()

    def status(self) -> dict:
        return {
            "ecosystem": "GLOBAL_OPERATING_SYSTEM_ECOSYSTEM",
            "layer": "INFRASTRUCTURE",
            "component": self.component.status(),
        }

    def health(self) -> dict:
        component_health = self.component.health()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "ecosystem_id": "global-operating-system-ecosystem",
            "status": "READY" if component_health["healthy"] else "INCOMPLETE",
            "healthy": component_health["healthy"],
            "component_health": component_health,
            "implementation_status": "METADATA_AND_CONTRACTS",
            "host_probing_enabled": False,
            "provider_operations_enabled": False,
        }


def get_manager():
    return GlobalOSEcosystemManager()
