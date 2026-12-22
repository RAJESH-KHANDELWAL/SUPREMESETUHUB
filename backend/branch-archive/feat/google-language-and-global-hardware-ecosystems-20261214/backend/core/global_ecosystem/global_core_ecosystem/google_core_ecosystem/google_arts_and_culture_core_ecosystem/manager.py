"""Metadata-only Google Core manager for Google Arts & Culture."""
import json
from pathlib import Path

class GoogleGoogleArtsCultureCoreManager:
    PRODUCT_NAME = "Google Arts & Culture"
    PRODUCT_ID = "GOOGLE-GOOGLE-ARTS-AND-CULTURE-CORE-ECOSYSTEM"

    def manifest(self):
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self):
        data = self.manifest()
        return {"provider": "Google", "product": self.PRODUCT_NAME, "product_id": self.PRODUCT_ID,
                "layer": "CORE", "profile_status": data["verification"]["product_profile"],
                "directory_membership": data["official_source"]["membership"], "live_connection_verified": False}

def get_manager():
    return GoogleGoogleArtsCultureCoreManager()
