"""Metadata-only discovery service for NASA POWER API."""
from ..catalog import get_api_provider
class NasaPowerApiManagerService:
    PROVIDER_SLUG = "nasa_power"
    def metadata(self): return get_api_provider(self.PROVIDER_SLUG)
