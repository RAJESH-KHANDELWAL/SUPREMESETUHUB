"""Product-level Anthropic API family metadata manager."""
from __future__ import annotations

API = {
    "provider": "anthropic",
    "product_id": "sessions",
    "product_name": "Managed Agent Sessions API",
    "api_folder": "anthropic_sessions_api_ecosystem",
    "api_status": "BETA",
    "official_endpoints": ["POST /v1/sessions","GET /v1/sessions/{session_id}","GET /v1/sessions/{session_id}/events/stream"],
    "official_documentation_url": "https://platform.claude.com/docs/en/api/sessions",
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
