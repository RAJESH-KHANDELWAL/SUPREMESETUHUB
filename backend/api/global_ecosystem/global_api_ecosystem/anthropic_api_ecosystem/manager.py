"""Provider-level manager for Anthropic's documented API catalog.

Inventory only: no credentials are read and no provider API calls are made.
"""
from __future__ import annotations

from typing import Any
from .anthropic_api_ecosystem import ANTHROPIC_API_ECOSYSTEM, list_anthropic_api_ecosystems


class AnthropicAPIEcosystemManager:
    NAME = "ANTHROPIC API ECOSYSTEM"
    PROVIDER = "Anthropic"
    ROOT_PATH = "backend/api/global_ecosystem/global_api_ecosystem/anthropic_api_ecosystem"

    def hierarchy(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "provider_work": "Anthropic products, developer APIs and platform capabilities",
            "api_ecosystem": self.NAME,
            "api_path": self.ROOT_PATH,
            "api_families": list_anthropic_api_ecosystems(),
        }

    def status(self) -> dict[str, Any]:
        children = ANTHROPIC_API_ECOSYSTEM["children"]
        return {
            "success": True,
            "provider": self.PROVIDER,
            "name": self.NAME,
            "api_family_count": len(children),
            "live_connection_verified": False,
            "api_calls_performed": 0,
        }

    def list_apis(self) -> dict[str, Any]:
        items = list_anthropic_api_ecosystems()
        return {"success": True, "count": len(items), "apis": items}

    def get_api(self, api_id: str) -> dict[str, Any] | None:
        needle = api_id.strip().casefold()
        if not needle:
            return None
        for item in ANTHROPIC_API_ECOSYSTEM["children"]:
            if item["id"].casefold() == needle or item["folder"].casefold() == needle:
                return dict(item)
        return None


def get_manager() -> AnthropicAPIEcosystemManager:
    return AnthropicAPIEcosystemManager()


__all__ = ["AnthropicAPIEcosystemManager", "get_manager"]
