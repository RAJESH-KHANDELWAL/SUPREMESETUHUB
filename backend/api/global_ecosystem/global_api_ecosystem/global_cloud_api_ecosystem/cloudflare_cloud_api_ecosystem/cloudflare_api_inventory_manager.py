"""Cloudflare API metadata manager. No HTTP calls or credentials."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def load_api_surface() -> dict:
    return json.loads((ROOT / "cloudflare_api_surface_inventory.json").read_text(encoding="utf-8"))

def list_resource_families(scope: str | None = None) -> list[dict]:
    rows = load_api_surface()["resource_families"]
    return [row for row in rows if scope is None or row["scope"] == scope]

def get_resource_family(resource_id: str) -> dict | None:
    return next((row for row in load_api_surface()["resource_families"] if row["id"] == resource_id), None)

if __name__ == "__main__":
    data = load_api_surface()
    print(json.dumps({"provider": data["provider"], "api_version": data["api_version"], "resource_family_count": len(data["resource_families"]), "mode": "offline_metadata"}, indent=2))
