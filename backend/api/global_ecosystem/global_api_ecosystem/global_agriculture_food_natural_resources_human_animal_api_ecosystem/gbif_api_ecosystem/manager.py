"""Metadata-only discovery facade for GBIF REST API."""
PROVIDER = {"slug": "gbif", "name": "GBIF REST API", "docs": "https://techdocs.gbif.org/en/openapi/", "runtime_verified": False}
class ProviderManager:
    def metadata(self): return dict(PROVIDER)
    def status(self): return {"provider": PROVIDER["slug"], "catalogue_only": True, "live_connection_verified": False, "requests_enabled": False}
def get_manager(): return ProviderManager()
