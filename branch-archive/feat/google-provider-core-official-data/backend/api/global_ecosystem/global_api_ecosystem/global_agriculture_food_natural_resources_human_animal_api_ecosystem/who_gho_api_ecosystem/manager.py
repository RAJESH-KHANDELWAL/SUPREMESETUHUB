"""Metadata-only discovery facade for WHO Global Health Observatory OData API."""
PROVIDER = {"slug": "who_gho", "name": "WHO Global Health Observatory OData API", "docs": "https://www.who.int/data/gho/info/gho-odata-api", "runtime_verified": False}
class ProviderManager:
    def metadata(self): return dict(PROVIDER)
    def status(self): return {"provider": PROVIDER["slug"], "catalogue_only": True, "live_connection_verified": False, "requests_enabled": False}
def get_manager(): return ProviderManager()
