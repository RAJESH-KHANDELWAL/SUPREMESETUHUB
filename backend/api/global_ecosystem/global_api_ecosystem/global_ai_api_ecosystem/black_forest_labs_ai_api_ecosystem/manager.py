"""Provider-specific metadata facade; no external API calls are performed."""
from ..manager import GlobalAIAPIManager


class ProviderAPIManager:
    PROVIDER_ID = "black_forest_labs"

    def status(self):
        provider = GlobalAIAPIManager().get_provider(self.PROVIDER_ID)
        if provider is None:
            return {"success": False, "error": "PROVIDER_NOT_REGISTERED", "provider_id": self.PROVIDER_ID}
        return {"success": True, "provider": provider, "runtime_execution_enabled": False}


def get_manager():
    return ProviderAPIManager()
