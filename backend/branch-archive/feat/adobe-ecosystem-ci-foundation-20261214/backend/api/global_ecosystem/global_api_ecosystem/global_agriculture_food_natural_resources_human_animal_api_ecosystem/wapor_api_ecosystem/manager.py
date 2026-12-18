"""Metadata-only manager for FAO WaPOR API v3."""
from .service import WaporApiManagerService
class WaporApiManager:
    def __init__(self): self._service = WaporApiManagerService()
    def metadata(self): return self._service.metadata()
    def status(self):
        item = self.metadata()
        return {"provider": item["slug"], "name": item["name"], "api_family_count": len(item["families"]), "live_connection_verified": False, "requests_enabled": False}
def get_manager(): return WaporApiManager()
