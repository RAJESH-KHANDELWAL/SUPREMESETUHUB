"""Anthropic API family metadata manager."""
API = {
    "provider": "anthropic",
    "product_id": "managed_agents",
    "product_name": "Managed Agents API umbrella",
    "api_folder": "anthropic_managed_agents_api_ecosystem",
    "api_status": "UMBRELLA",
    "official_endpoints": [],
    "official_documentation_url": "https://platform.claude.com/docs/en/agents-and-tools/managed-agents/overview",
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
