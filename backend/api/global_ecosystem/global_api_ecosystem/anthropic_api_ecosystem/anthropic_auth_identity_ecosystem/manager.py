"""Anthropic API family metadata manager."""
API = {
    "provider": "anthropic",
    "product_id": "auth_identity",
    "product_name": "Authentication and Workload Identity",
    "api_folder": "anthropic_auth_identity_ecosystem",
    "api_status": "AUTHENTICATION_CAPABILITY_NOT_PRODUCT_API",
    "official_endpoints": [],
    "official_documentation_url": "https://platform.claude.com/docs/en/api/overview",
    "live_connection_verified": False,
    "api_calls_performed": 0,
}
class AnthropicProductAPIManager:
    def get_api(self): return dict(API)
    def status(self): return {"success": True, **self.get_api()}
    def is_implementable(self):
        return API["api_status"] in {"DOCUMENTED", "PREVIEW", "BETA"}
def get_manager(): return AnthropicProductAPIManager()
__all__ = ["AnthropicProductAPIManager", "get_manager", "API"]
