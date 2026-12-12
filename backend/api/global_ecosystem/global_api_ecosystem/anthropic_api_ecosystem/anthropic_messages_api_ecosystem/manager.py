"""Product-level Anthropic API family metadata manager."""
from __future__ import annotations

API = {
    "provider": "anthropic",
    "product_id": "messages",
    "product_name": "Messages API",
    "api_folder": "anthropic_messages_api_ecosystem",
    "api_status": "DOCUMENTED",
    "official_endpoints": ["POST /v1/messages"],
    "official_documentation_url": "https://platform.claude.com/docs/en/api/messages",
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
