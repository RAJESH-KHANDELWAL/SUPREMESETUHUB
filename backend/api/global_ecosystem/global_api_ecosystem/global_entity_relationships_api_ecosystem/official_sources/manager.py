"""Read-only API adapter over the CORE official-source registry."""
from __future__ import annotations
from typing import Any

class OfficialSourcesAPIManager:
    def __init__(self):
        from backend.core.global_ecosystem.global_core_ecosystem.global_entity_relationships_core_ecosystem.official_sources.manager import get_manager as get_core_manager
        self._core = get_core_manager()

    def status(self) -> dict[str, Any]:
        return {"success": True, "api_mode": "READ_ONLY_ADAPTER", "core": self._core.status()}

    def list_sources(self, jurisdiction=None, authority_type=None, domain=None):
        return self._core.list_sources(jurisdiction, authority_type, domain)

    def get_source(self, source_id):
        return self._core.get_source(source_id)

_manager = OfficialSourcesAPIManager()
def get_manager():
    return _manager
