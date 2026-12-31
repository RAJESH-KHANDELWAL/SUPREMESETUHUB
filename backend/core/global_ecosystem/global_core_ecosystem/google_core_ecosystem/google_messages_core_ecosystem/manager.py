"""Metadata-only Google Core manager for Google Messages."""
import json
from pathlib import Path

class GoogleMessagesCoreManager:
    PRODUCT_NAME = "Google Messages"
    PRODUCT_ID = "google_messages"
    PACKAGE_ID = "GOOGLE-MESSAGES-CORE-ECOSYSTEM"

    def manifest(self):
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self):
        data = self.manifest()
        return {"provider": "Google", "product": self.PRODUCT_NAME, "product_id": self.PRODUCT_ID,
                "package_id": self.PACKAGE_ID,
                "layer": "CORE", "profile_status": data["verification"]["product_profile"],
                "directory_membership": data["official_source"]["membership"], "live_connection_verified": False}

def get_manager():
    return GoogleMessagesCoreManager()


PRODUCT = {"product_id": "google_messages", "product_name": "Google Messages", "category": "COMMUNICATION", "source": "https://about.google/products/", "source_status": "OFFICIAL_DIRECTORY_LISTED", "api_status": "NOT_ASSESSED"}

def get_product():
    return dict(PRODUCT)
