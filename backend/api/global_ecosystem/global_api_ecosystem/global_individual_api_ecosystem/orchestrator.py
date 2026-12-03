"""Read-only discovery for the Global Individual API ecosystem."""
from .catalog import get_catalog, get_modules, get_module

class GlobalIndividualAPIOrchestrator:
    def modules(self):
        items = get_modules()
        return {"items": items, "count": len(items)}

    def get_module(self, module_id: str):
        return get_module(module_id)

    def health(self):
        return {
            "status": "HEALTHY_METADATA_ONLY",
            "catalog_loaded": True,
            "module_count": len(get_modules()),
            "connected": False,
            "live_api_calls": 0,
            "persistence_enabled": False,
        }
