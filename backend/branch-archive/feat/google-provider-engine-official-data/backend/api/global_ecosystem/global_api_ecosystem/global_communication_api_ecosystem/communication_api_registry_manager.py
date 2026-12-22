"""Read-only communication API evidence registry; no HTTP requests."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def load_registry() -> dict:
    return json.loads((ROOT / "official_api_registry.json").read_text(encoding="utf-8"))

def list_provider_api_evidence(*, status: str | None = None) -> list[dict]:
    rows = load_registry()["providers"]
    return [r for r in rows if status is None or r["documentation_status"] == status]

def get_provider_api_evidence(provider_id: str) -> dict | None:
    return next((r for r in load_registry()["providers"] if r["provider_id"] == provider_id), None)

def registry_status() -> dict:
    data = load_registry()
    return {"provider_reference_count": data["provider_reference_count"], "official_documentation_references": data["official_documentation_references"], "not_verified_count": data["not_verified_count"], "live_integrations_verified": 0}

if __name__ == "__main__": print(json.dumps(registry_status(), indent=2))
