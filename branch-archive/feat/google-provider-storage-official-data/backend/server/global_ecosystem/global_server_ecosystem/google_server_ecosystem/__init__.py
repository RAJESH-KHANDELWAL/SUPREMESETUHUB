"""Google Cloud provider adapter and SERVER product inventory package."""
from ..provider_base import ServerProviderAdapter
from .manager import GoogleServerEcosystemManager, get_manager


class GoogleServerEcosystem(ServerProviderAdapter):
    """Injectable Google Cloud SERVER adapter; no live connection by default."""

    provider_id = "google"
    display_name = "Google Cloud"
    capabilities = ("cloud-server-management", "server-lifecycle")


PROVIDER_ID = GoogleServerEcosystem.provider_id
DISPLAY_NAME = GoogleServerEcosystem.display_name
OWNING_DOMAIN = "SERVER"

__all__ = [
    "GoogleServerEcosystem",
    "GoogleServerEcosystemManager",
    "get_manager",
    "PROVIDER_ID",
    "DISPLAY_NAME",
    "OWNING_DOMAIN",
]
