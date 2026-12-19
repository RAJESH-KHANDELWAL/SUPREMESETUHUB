"""Catalog manager for WiFi provider integrations; no network side effects."""
from .catalog import get_catalog

class WiFiProviderManager:
    def catalog(self) -> dict:
        return get_catalog()

    def is_listed(self, provider: str) -> bool:
        return isinstance(provider, str) and provider.strip() in get_catalog()["providers"]
