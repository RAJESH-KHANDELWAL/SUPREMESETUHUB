"""Metadata-only discovery service for USGS Water Data APIs."""
from ..catalog import get_api_provider
class UsgsWaterDataApiManagerService:
    PROVIDER_SLUG = "usgs_water_data"
    def metadata(self): return get_api_provider(self.PROVIDER_SLUG)
