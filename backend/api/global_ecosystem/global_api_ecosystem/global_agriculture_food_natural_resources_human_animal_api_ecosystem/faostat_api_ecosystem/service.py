"""Metadata-only discovery service for FAOSTAT API."""
from ..catalog import get_api_provider
class FaostatApiManagerService:
    PROVIDER_SLUG = "faostat"
    def metadata(self): return get_api_provider(self.PROVIDER_SLUG)
