"""Metadata-only Google Core manager for Android Auto."""
from __future__ import annotations
import json
from pathlib import Path

class GoogleAndroidAutoCoreManager:
    PRODUCT_NAME = "Android Auto"
    PRODUCT_ID = "GOOGLE-GOOGLE-ANDROID-AUTO-CORE-ECOSYSTEM"

    def manifest(self) -> dict:
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self) -> dict:
        data = self.manifest()
        return {"provider":"Google","product":self.PRODUCT_NAME,"product_id":self.PRODUCT_ID,
                "layer":"CORE","directory_membership":data["official_source"]["membership"],
                "product_profile":data["verification"]["product_profile"],"live_connection_verified":False}

def get_manager():
    return GoogleAndroidAutoCoreManager()
