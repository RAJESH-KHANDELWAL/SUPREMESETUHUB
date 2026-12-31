"""Metadata-only Google Core manager for Cars with Google built-in."""
import json
from pathlib import Path

class GoogleCarsWithGoogleBuiltInCoreManager:
    PRODUCT_NAME = "Cars with Google built-in"
    PRODUCT_ID = "cars_with_google_built_in"
    PACKAGE_ID = "GOOGLE-CARS-WITH-GOOGLE-BUILT-IN-CORE-ECOSYSTEM"

    def manifest(self):
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self):
        data = self.manifest()
        return {"provider": "Google", "product": self.PRODUCT_NAME, "product_id": self.PRODUCT_ID,
                "package_id": self.PACKAGE_ID,
                "layer": "CORE", "profile_status": data["verification"]["product_profile"],
                "directory_membership": data["official_source"]["membership"], "live_connection_verified": False}

def get_manager():
    return GoogleCarsWithGoogleBuiltInCoreManager()
