"""Read-only manager for the Entity Relationships API data package."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REGISTRIES = (
    "entity_relationships.json",
    "official_interoperability_standards_registry.json",
    "api_capability_registry.json",
)

def get_status() -> dict:
    return {
        "package": "GLOBAL-ENTITY-RELATIONSHIPS-API-DATA",
        "mode": "LOCAL_READ_ONLY",
        "registries": {
            name: (ROOT / name).exists()
            for name in REGISTRIES
        },
    }

def load_registry(name: str) -> dict:
    if name not in REGISTRIES:
        raise ValueError("Unknown API data registry")
    path = ROOT / name
    return json.loads(path.read_text(encoding="utf-8"))
