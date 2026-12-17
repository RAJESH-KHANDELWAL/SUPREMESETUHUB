"""Read-only access to the canonical communication provider and domain registries."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def _load(name: str) -> dict:
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def list_providers(*, family: str | None = None, region: str | None = None) -> list[dict]:
    rows = _load("provider_directory_registry.json")["providers"]
    return [r for r in rows if (family is None or r["family"] == family) and (region is None or r["region"] == region)]

def get_provider(provider_id: str) -> dict | None:
    return next((r for r in list_providers() if r["id"] == provider_id), None)

def list_domains() -> list[dict]:
    return _load("communication_domain_registry.json")["domains"]

def inventory_status() -> dict:
    data = _load("provider_directory_registry.json")
    return {"provider_count": data["provider_count"], "domain_count": data["domain_count"], "service_family_count": data["service_family_count"], "live_integrations_verified": 0}

if __name__ == "__main__":
    print(json.dumps(inventory_status(), indent=2))
