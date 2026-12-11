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
ADAPTER_CLASS = GoogleServerEcosystem
LAYER = "SERVER"
PACKAGE_KIND = "PROVIDER_SERVER_ECOSYSTEM"


def describe_server_provider():
    """Return offline SERVER provider metadata without probing connectivity."""
    return {
        "layer": LAYER,
        "provider_id": PROVIDER_ID,
        "display_name": DISPLAY_NAME,
        "owning_domain": OWNING_DOMAIN,
        "package_kind": PACKAGE_KIND,
        "adapter_class": ADAPTER_CLASS.__name__,
        "connection_status": "NOT_PROBED",
    }


__all__ = [
    "GoogleServerEcosystem", "PROVIDER_ID", "DISPLAY_NAME", "OWNING_DOMAIN",
    "ADAPTER_CLASS", "LAYER", "PACKAGE_KIND", "describe_server_provider",
]
