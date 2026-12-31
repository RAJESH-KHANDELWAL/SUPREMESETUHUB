"""Metadata-only Google Core manager for Google Play Pass."""
import json
from pathlib import Path

class GooglePlayPassCoreManager:
    PRODUCT_NAME = "Google Play Pass"
    PRODUCT_ID = "google_play_pass"
    PACKAGE_ID = "GOOGLE-PLAY-PASS-CORE-ECOSYSTEM"

    def manifest(self):
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self):
        data = self.manifest()
        return {"provider": "Google", "product": self.PRODUCT_NAME, "product_id": self.PRODUCT_ID,
                "package_id": self.PACKAGE_ID,
                "layer": "CORE", "profile_status": data["verification"]["product_profile"],
                "directory_membership": data["official_source"]["membership"], "live_connection_verified": False}

def get_manager():
    return GooglePlayPassCoreManager()
