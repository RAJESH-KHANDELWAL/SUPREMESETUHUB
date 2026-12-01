"""Metadata-only discovery facade for UN Comtrade API."""
PROVIDER = {"slug": "un_comtrade", "name": "UN Comtrade API", "docs": "https://comtrade.un.org/en/api-docs", "runtime_verified": False}
class ProviderManager:
    def metadata(self): return dict(PROVIDER)
    def status(self): return {"provider": PROVIDER["slug"], "catalogue_only": True, "live_connection_verified": False, "requests_enabled": False}
def get_manager(): return ProviderManager()
