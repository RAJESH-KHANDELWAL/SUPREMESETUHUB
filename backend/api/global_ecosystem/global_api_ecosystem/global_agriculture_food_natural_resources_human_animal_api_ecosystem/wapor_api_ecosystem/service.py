"""Metadata-only discovery service for FAO WaPOR API v3."""
from ..catalog import get_api_provider
class WaporApiManagerService:
    PROVIDER_SLUG = "wapor"
    def metadata(self): return get_api_provider(self.PROVIDER_SLUG)
