"""Metadata-only Google Core manager for Google Arts & Culture."""
import json
from pathlib import Path

PRODUCT = json.loads("{\"provider\":\"google\",\"product_id\":\"google_art_and_culture\",\"product_name\":\"Google Arts & Culture\",\"category\":\"ARTS_AND_CULTURE\",\"core_folder\":\"google_arts_and_culture_core_ecosystem\",\"api_folder\":\"google_art_and_culture_api_ecosystem\",\"registration_status\":\"CATALOG_REGISTERED\",\"live_connection_verified\":false}")

class GoogleArtsCultureCoreManager:
    PRODUCT_NAME = "Google Arts & Culture"
    PRODUCT_ID = "google_art_and_culture"
    PACKAGE_ID = "GOOGLE-ARTS-AND-CULTURE-CORE-ECOSYSTEM"

    def get_product(self):
        return dict(PRODUCT)

    def capabilities(self):
        return {"success": True, "product_id": self.PRODUCT_ID, "declared": [],
                "note": "Catalog registration does not imply executable capabilities."}

    def manifest(self):
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self):
        data = self.manifest()
        return {"success": True, **self.get_product(), "provider": "Google", "product": self.PRODUCT_NAME, "product_id": self.PRODUCT_ID,
                "package_id": self.PACKAGE_ID,
                "layer": "CORE", "profile_status": data["verification"]["product_profile"],
                "directory_membership": data["official_source"]["membership"], "live_connection_verified": False}

GoogleProductCoreManager = GoogleArtsCultureCoreManager

def get_manager():
    return GoogleArtsCultureCoreManager()
