"""Metadata-only manager for USGS Water Data APIs."""
from .service import UsgsWaterDataApiManagerService
class UsgsWaterDataApiManager:
    def __init__(self): self._service = UsgsWaterDataApiManagerService()
    def metadata(self): return self._service.metadata()
    def status(self):
        item = self.metadata()
        return {"provider": item["slug"], "name": item["name"], "api_family_count": len(item["families"]), "live_connection_verified": False, "requests_enabled": False}
def get_manager(): return UsgsWaterDataApiManager()
