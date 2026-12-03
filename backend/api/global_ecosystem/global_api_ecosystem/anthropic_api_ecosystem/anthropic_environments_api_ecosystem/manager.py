"""Product-level Anthropic API family metadata manager."""
from __future__ import annotations

API = {
    "provider": "anthropic",
    "product_id": "environments",
    "product_name": "Managed Agent Environments API",
    "api_folder": "anthropic_environments_api_ecosystem",
    "api_status": "BETA",
    "official_endpoints": ["POST /v1/environments","GET /v1/environments","GET /v1/environments/{environment_id}"],
    "official_documentation_url": "https://platform.claude.com/docs/en/api/environments",
    "live_connection_verified": False,
    "api_calls_performed": 0,
}

class AnthropicProductAPIManager:
    def get_api(self):
        return dict(API)

    def status(self):
        return {"success": True, **self.get_api()}

    def is_implementable(self):
        return API["api_status"] in {"DOCUMENTED", "PREVIEW", "BETA"}

def get_manager():
    return AnthropicProductAPIManager()

__all__ = ["AnthropicProductAPIManager", "get_manager", "API"]
