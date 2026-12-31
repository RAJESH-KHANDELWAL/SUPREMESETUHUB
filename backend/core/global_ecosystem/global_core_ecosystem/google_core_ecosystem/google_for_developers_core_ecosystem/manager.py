"""Metadata-only Google Core manager for Google for Developers."""
import json
from pathlib import Path

PRODUCT = json.loads("{\"provider\":\"google\",\"product_id\":\"google_developers\",\"product_name\":\"Google for Developers\",\"category\":\"DEVELOPER_RESOURCES\",\"core_folder\":\"google_for_developers_core_ecosystem\",\"api_folder\":\"google_developers_api_ecosystem\",\"registration_status\":\"CATALOG_REGISTERED\",\"live_connection_verified\":false}")

class GoogleForDevelopersCoreManager:
    PRODUCT_NAME = "Google for Developers"
    PRODUCT_ID = "google_developers"
    PACKAGE_ID = "GOOGLE-FOR-DEVELOPERS-CORE-ECOSYSTEM"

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

GoogleProductCoreManager = GoogleForDevelopersCoreManager

def get_manager():
    return GoogleForDevelopersCoreManager()
