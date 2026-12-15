"""Metadata-only service contract for WHO Global Health Observatory OData API."""
from .manager import PROVIDER
class ProviderService:
    def metadata(self): return dict(PROVIDER)
    def health(self): return {"status": "DOCUMENTED_NOT_RUNTIME_VERIFIED", "network_check_performed": False}
