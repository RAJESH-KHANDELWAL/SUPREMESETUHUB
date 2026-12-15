"""Metadata-only Google Core manager for Google for Developers."""
import json
from pathlib import Path

class GoogleGoogleForDevelopersCoreManager:
    PRODUCT_NAME = "Google for Developers"
    PRODUCT_ID = "GOOGLE-GOOGLE-FOR-DEVELOPERS-CORE-ECOSYSTEM"

    def manifest(self):
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self):
        data = self.manifest()
        return {"provider": "Google", "product": self.PRODUCT_NAME, "product_id": self.PRODUCT_ID,
                "layer": "CORE", "profile_status": data["verification"]["product_profile"],
                "directory_membership": data["official_source"]["membership"], "live_connection_verified": False}

def get_manager():
    return GoogleGoogleForDevelopersCoreManager()
