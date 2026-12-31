"""Metadata-only Google Core manager for Chromebook and ChromeOS."""
import json
from pathlib import Path

class GoogleChromebookAndChromeOSCoreManager:
    PRODUCT_NAME = "Chromebook and ChromeOS"
    PRODUCT_ID = "chromebook_and_chromeos"
    PACKAGE_ID = "GOOGLE-CHROMEBOOK-AND-CHROMEOS-CORE-ECOSYSTEM"

    def manifest(self):
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self):
        data = self.manifest()
        return {"provider": "Google", "product": self.PRODUCT_NAME, "product_id": self.PRODUCT_ID,
                "package_id": self.PACKAGE_ID,
                "layer": "CORE", "profile_status": data["verification"]["product_profile"],
                "directory_membership": data["official_source"]["membership"], "live_connection_verified": False}

def get_manager():
    return GoogleChromebookAndChromeOSCoreManager()
