"""Metadata-only Google Core manager for AI for Developers."""
import json
from pathlib import Path

class GoogleAIForDevelopersCoreManager:
    PRODUCT_NAME = "AI for Developers"
    PRODUCT_ID = "ai_for_developers"
    PACKAGE_ID = "GOOGLE-AI-FOR-DEVELOPERS-CORE-ECOSYSTEM"

    def manifest(self):
        return json.loads((Path(__file__).parent / "product_manifest.json").read_text(encoding="utf-8"))

    def status(self):
        data = self.manifest()
        return {"provider": "Google", "product": self.PRODUCT_NAME, "product_id": self.PRODUCT_ID,
                "package_id": self.PACKAGE_ID,
                "layer": "CORE", "profile_status": data["verification"]["product_profile"],
                "directory_membership": data["official_source"]["membership"], "live_connection_verified": False}

def get_manager():
    return GoogleAIForDevelopersCoreManager()
