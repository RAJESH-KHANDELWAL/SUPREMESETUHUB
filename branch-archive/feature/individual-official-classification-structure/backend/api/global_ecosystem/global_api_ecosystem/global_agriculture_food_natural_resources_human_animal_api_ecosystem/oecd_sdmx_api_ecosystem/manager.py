"""Metadata-only discovery facade for OECD Data API (SDMX)."""
PROVIDER = {"slug": "oecd_sdmx", "name": "OECD Data API (SDMX)", "docs": "https://www.oecd.org/en/data/insights/data-explainers/2024/09/api.html", "runtime_verified": False}
class ProviderManager:
    def metadata(self): return dict(PROVIDER)
    def status(self): return {"provider": PROVIDER["slug"], "catalogue_only": True, "live_connection_verified": False, "requests_enabled": False}
def get_manager(): return ProviderManager()
