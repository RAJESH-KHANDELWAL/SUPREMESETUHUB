"""Python manager for the Bada Business CORE links catalogue."""
from __future__ import annotations
from typing import Any
from .service import BadaBusinessLinksCoreService

class BadaBusinessLinksCoreManager:
    def __init__(self, service: BadaBusinessLinksCoreService | None = None) -> None:
        self.service = service or BadaBusinessLinksCoreService()
    def list_links(self) -> dict[str, Any]: return self.service.list()
    def list_all_links(self) -> dict[str, Any]: return self.service.list_all()
    def get_link(self, link_id: str) -> dict[str, Any] | None: return self.service.get_link(link_id)
    def extract_referral_code(self, url: str) -> dict[str, Any]: return self.service.extract_referral_code(url)
    def status(self) -> dict[str, Any]:
        result = self.list_all_links()
        return {"success": bool(result.get("success")), "module": "bada_business_core_links",
                "link_count": result.get("count", 0), "mode": "READ_ONLY"}
def get_manager() -> BadaBusinessLinksCoreManager: return BadaBusinessLinksCoreManager()
__all__ = ["BadaBusinessLinksCoreManager", "get_manager"]
