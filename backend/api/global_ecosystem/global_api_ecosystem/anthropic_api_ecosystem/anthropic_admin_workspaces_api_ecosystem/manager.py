"""Anthropic API family metadata manager."""
API = {
    "provider": "anthropic",
    "product_id": "admin_workspaces",
    "product_name": "Admin API and Workspaces",
    "api_folder": "anthropic_admin_workspaces_api_ecosystem",
    "api_status": "DOCUMENTED",
    "official_endpoints": ["Admin API endpoints; individual operations require reference verification"],
    "official_documentation_url": "https://platform.claude.com/docs/en/api/admin",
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
