"""Read-only manager facade for the global hosting provider catalogue."""
from copy import deepcopy

from .catalog import ROOT, get_catalog, get_provider, list_providers

ECOSYSTEM = "global_hosting_core_ecosystem"
MODULES = ["authentication", "capabilities", "docs", "events", "lifecycle", "models", "schemas", "security", "services", "tests"]


class GlobalHostingCoreManager:
    """Expose catalogue metadata without claiming live provider connectivity."""

    def status(self):
        providers = list_providers()
        return {
            "ecosystem": ECOSYSTEM,
            "ecosystem_id": ROOT["ecosystem_id"],
            "provider_count": len(providers),
            "provider_package_count": len(providers),
            "modules_per_provider": list(MODULES),
            "status": "CORE_CATALOG_ONLY",
            "live_connection_verified": False,
        }

    def get_provider(self, provider_id):
        provider = get_provider(provider_id)
        return deepcopy(provider) if provider is not None else None

    def list_providers(self):
        return deepcopy(list_providers())

    def catalog(self):
        return deepcopy(get_catalog())


def get_manager():
    return GlobalHostingCoreManager()


def ecosystem_status():
    return get_manager().status()
