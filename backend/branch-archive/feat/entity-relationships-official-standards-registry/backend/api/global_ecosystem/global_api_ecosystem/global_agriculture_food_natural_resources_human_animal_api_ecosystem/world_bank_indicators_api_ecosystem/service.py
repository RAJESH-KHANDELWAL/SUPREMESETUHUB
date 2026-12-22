"""Metadata-only discovery service for World Bank Indicators API v2."""
from ..catalog import get_api_provider
class WorldBankIndicatorsApiManagerService:
    PROVIDER_SLUG = "world_bank_indicators"
    def metadata(self): return get_api_provider(self.PROVIDER_SLUG)
