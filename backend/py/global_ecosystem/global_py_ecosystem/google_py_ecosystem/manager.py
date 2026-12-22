"""Safe, offline-first manager for Google Python integration readiness."""
from __future__ import annotations

from importlib.util import find_spec
from typing import Any


class GooglePythonEcosystemManager:
    """Describe optional official SDK availability without creating clients."""

    NAME = "GOOGLE PYTHON ECOSYSTEM"
    SDK_MODULES = {
        "google-api-python-client": "googleapiclient",
        "google-auth": "google.auth",
        "google-cloud-storage": "google.cloud.storage",
        "google-cloud-bigquery": "google.cloud.bigquery",
        "google-cloud-firestore": "google.cloud.firestore",
    }

    @staticmethod
    def _module_available(module_name: str) -> bool:
        try:
            return find_spec(module_name) is not None
        except (ImportError, ModuleNotFoundError, ValueError):
            return False

    def inventory(self) -> dict[str, Any]:
        """Return installed SDK signals; no imports, credentials, or network calls."""
        packages = {
            package: self._module_available(module)
            for package, module in self.SDK_MODULES.items()
        }
        return {
            "name": self.NAME,
            "language": "python",
            "packages": packages,
            "installed_package_count": sum(packages.values()),
            "package_count": len(packages),
            "live_google_connection_verified": False,
        }

    def health(self) -> dict[str, Any]:
        inventory = self.inventory()
        return {
            "name": self.NAME,
            "healthy": True,
            "checks": {
                "offline_inventory": True,
                "no_implicit_credentials": True,
                "no_network_side_effects": True,
            },
            "live_google_connection_verified": inventory["live_google_connection_verified"],
            "installed_package_count": inventory["installed_package_count"],
        }


def get_manager() -> GooglePythonEcosystemManager:
    return GooglePythonEcosystemManager()
