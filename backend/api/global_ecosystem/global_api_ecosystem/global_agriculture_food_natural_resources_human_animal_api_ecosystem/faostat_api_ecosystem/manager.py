"""Metadata-only manager for FAOSTAT API."""
from .service import FaostatApiManagerService
class FaostatApiManager:
    def __init__(self): self._service = FaostatApiManagerService()
    def metadata(self): return self._service.metadata()
    def status(self):
        item = self.metadata()
        return {"provider": item["slug"], "name": item["name"], "api_family_count": len(item["families"]), "live_connection_verified": False, "requests_enabled": False}
def get_manager(): return FaostatApiManager()
