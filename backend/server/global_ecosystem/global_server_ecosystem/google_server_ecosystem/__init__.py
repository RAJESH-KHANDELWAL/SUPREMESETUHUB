"""Google Cloud provider adapter and SERVER ecosystem inventory interface."""
from ..provider_base import ServerProviderAdapter


class GoogleServerEcosystem(ServerProviderAdapter):
    """Offline Google provider adapter; remote execution requires injection."""

    provider_id = "google"
    display_name = "Google Cloud"
    capabilities = ("cloud-server-management", "server-lifecycle")


PROVIDER_ID = "google"
DISPLAY_NAME = "Google Cloud"
OWNING_DOMAIN = "SERVER"

__all__ = ["GoogleServerEcosystem", "PROVIDER_ID", "DISPLAY_NAME", "OWNING_DOMAIN"]
