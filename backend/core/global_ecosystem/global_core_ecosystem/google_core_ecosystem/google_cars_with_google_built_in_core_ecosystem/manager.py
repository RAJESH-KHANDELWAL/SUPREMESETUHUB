"""Metadata-only Google Core manager for Cars with Google built-in."""
from __future__ import annotations
import json
from pathlib import Path

class GoogleCarsWithGoogleBuiltInCoreManager:
    PRODUCT_NAME = "Cars with Google built-in"
    PRODUCT_ID = "GOOGLE-GOOGLE-CARS-WITH-GOOGLE-BUILT-IN-CORE-ECOSYSTEM"

    def manifest(self) -> dict:
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self) -> dict:
        data = self.manifest()
        return {"provider":"Google","product":self.PRODUCT_NAME,"product_id":self.PRODUCT_ID,
                "layer":"CORE","directory_membership":data["official_source"]["membership"],
                "product_profile":data["verification"]["product_profile"],"live_connection_verified":False}

def get_manager():
    return GoogleCarsWithGoogleBuiltInCoreManager()
