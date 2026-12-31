"""Public facade for the Bada Business CORE service."""
from __future__ import annotations
from typing import Any
from .links.manager import BadaBusinessLinksCoreManager as BadaBusinessLinksCoreManager
from .service import BadaBusinessCoreService

class BadaBusinessCoreManager:
    def __init__(self, service: BadaBusinessCoreService | None = None) -> None:
        self.service = service or BadaBusinessCoreService()
    def status(self) -> dict[str, Any]: return self.service.status()
    def programs(self) -> dict[str, Any]: return self.service.list_programs()
    def program(self, program_id: str) -> dict[str, Any]: return self.service.get_program(program_id)
    def courses(self) -> dict[str, Any]: return self.service.list_courses()
    def search_courses(self, query: str) -> dict[str, Any]: return self.service.search_courses(query)
    def events(self) -> dict[str, Any]: return self.service.list_events()
    def links(self) -> dict[str, Any]: return self.service.list_links()
    def products(self) -> dict[str, Any]: return self.service.list_products()
    def validate_registration(self, payload: dict[str, Any]) -> dict[str, Any]: return self.service.validate_registration(payload)

PRODUCT = {
    "provider": "bada_business", "product_id": "bada_business",
    "product_name": "Bada Business", "category": "BUSINESS_EDUCATION_AND_COACHING",
    "core_folder": "bada_business_core_ecosystem",
    "api_folder": "bada_business_api_ecosystem",
    "registration_status": "CATALOG_REGISTERED", "live_connection_verified": False,
}

class BadaBusinessProductCoreManager:
    """Product-level facade integrated into the existing Bada Business CORE package."""
    def __init__(self, core: BadaBusinessCoreManager | None = None) -> None:
        self.core = core or BadaBusinessCoreManager()
    def get_product(self) -> dict[str, Any]:
        return dict(PRODUCT)
    def status(self) -> dict[str, Any]:
        core_status = self.core.status()
        links = self.core.links()
        return {"success": True, **self.get_product(),
                "link_count": links.get("count", 0),
                "catalog_status": core_status.get("status")}
    def capabilities(self) -> dict[str, Any]:
        return {"success": True, "product_id": PRODUCT["product_id"],
                "declared": ["read_link_catalog", "read_product_metadata"],
                "note": "Catalogue capabilities only; no authenticated provider operations are implemented."}

def get_product_manager() -> BadaBusinessProductCoreManager:
    return BadaBusinessProductCoreManager()
