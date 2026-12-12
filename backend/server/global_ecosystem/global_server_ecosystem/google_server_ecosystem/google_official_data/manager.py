"""Read-only SERVER official Google catalog view."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

DOMAIN = "server"
DOMAIN_LABEL = "SERVER"
SCOPE = "Google official server, hosting, runtime, networking and infrastructure references where supported by official source evidence. Do not infer a Google-branded server product from generic server architecture."

def _canonical_registry_path() -> Path:
    for ancestor in Path(__file__).resolve().parents:
        candidate = ancestor / "global_ecosystem" / "google_ecosystem" / "official_source_registry.json"
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("Canonical Google official source registry not found")

def get_official_sources() -> list[dict[str, Any]]:
    registry = json.loads(_canonical_registry_path().read_text(encoding="utf-8"))
    return list(registry.get("sources", []))

def get_status() -> dict[str, Any]:
    sources = get_official_sources()
    return {
        "provider": "Google",
        "domain": DOMAIN,
        "domain_label": DOMAIN_LABEL,
        "scope": SCOPE,
        "official_source_count": len(sources),
        "official_sources": sources,
        "classification_is_repository_defined": True,
        "global_google_product_total": None,
        "live_sync_performed": False,
        "read_only": True,
    }

def get_manager():
    return get_status()
