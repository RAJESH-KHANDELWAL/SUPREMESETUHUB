"""Metadata-only manager for TensorFlow Lite GPU Delegate API for Google Play services."""
from __future__ import annotations
import json
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent

def get_metadata() -> dict:
    return json.loads((PACKAGE_DIR / "official_metadata.json").read_text(encoding="utf-8"))

def get_lifecycle() -> dict:
    return json.loads((PACKAGE_DIR / "lifecycle_status.json").read_text(encoding="utf-8"))

def get_capabilities() -> dict:
    return json.loads((PACKAGE_DIR / "capabilities.json").read_text(encoding="utf-8"))

def get_status() -> dict:
    return {"connected": False, "execution_enabled": False, "mode": "metadata_only", "entity_type": get_metadata()["entity_type"]}

if __name__ == "__main__":
    print(json.dumps({"metadata": get_metadata(), "status": get_status()}, indent=2, ensure_ascii=False))
