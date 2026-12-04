"""Metadata-only discovery service for Copernicus Data Space / Sentinel Hub APIs."""
from ..catalog import get_api_provider
class CopernicusSentinelHubApiManagerService:
    PROVIDER_SLUG = "copernicus_sentinel_hub"
    def metadata(self): return get_api_provider(self.PROVIDER_SLUG)
