"""Independent manager for GLOBAL DATABASE; no API/CORE delegation."""
from .catalog import list_engines
from .registry import EngineRegistry


class EcosystemEngineManager:
    def __init__(self):
        self.registry = EngineRegistry()
        self.catalog = list_engines()

    def register(self, key, value):
        return self.registry.register(key, value)

    def get(self, key):
        return self.registry.get(key)

    def status(self):
        registered_count = self.registry.count()
        return {
            "layer": "ENGINE",
            "ecosystem": "GLOBAL DATABASE",
            "catalog_count": len(self.catalog),
            "registered_count": registered_count,
            "structure_status": "READY",
            "status": (
                "NOT_CONFIGURED"
                if registered_count == 0
                else "REGISTERED_NOT_HEALTH_CHECKED"
            ),
            "implementation_status": "PROVIDER_RUNTIME_REQUIRES_CONFIGURATION_AND_HEALTH_CHECK",
            "operational_ready": False,
        }
