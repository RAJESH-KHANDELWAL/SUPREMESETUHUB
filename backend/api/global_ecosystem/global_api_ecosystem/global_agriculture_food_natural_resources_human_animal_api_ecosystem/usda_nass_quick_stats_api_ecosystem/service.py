"""Provider service metadata contract; no transport is performed."""
from .manager import PROVIDER
class ProviderService:
    def metadata(self): return dict(PROVIDER)
    def health(self): return {"status":"DOCUMENTED_NOT_RUNTIME_VERIFIED","network_check_performed":False}
