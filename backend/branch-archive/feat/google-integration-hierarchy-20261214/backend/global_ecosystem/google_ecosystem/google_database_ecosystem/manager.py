"""Evidence-aware read-only manager for Google DATABASE."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def _read(name):
    with (ROOT / name).open("r", encoding="utf-8") as stream:
        return json.load(stream)

def status():
    scope = _read("catalog_scope.json")
    inventory = _read("layer_inventory.json")
    sources = _read("official_sources.json")
    if scope.get("layer") != "DATABASE":
        raise ValueError("LAYER_SCOPE_MISMATCH")
    rows = sources.get("sources", []) if isinstance(sources, dict) else sources
    if not isinstance(rows, list):
        raise ValueError("OFFICIAL_SOURCES_MUST_BE_A_LIST")
    return {
        "ecosystem": "Google",
        "layer": "DATABASE",
        "status": "metadata_index_ready",
        "classification": inventory.get("classification", "repository_defined_technical_view"),
        "official_google_taxonomy": inventory.get("official_google_taxonomy", False),
        "repository_directory_count": inventory.get("direct_child_directory_count_in_canonical_package", inventory.get("repository_package_count")),
        "official_source_count": len(rows),
        "official_source_ids": [x.get("id") or x.get("source_id") for x in rows if isinstance(x, dict)],
        "required_files": {name: (ROOT / name).is_file() for name in ("README.md", "catalog_scope.json", "layer_inventory.json", "official_sources.json", "manager.py", "manager.php", "test.py", "test_manager.py")},
        "live_google_connection_verified": False,
        "private_google_internal_details_claimed": False
    }

if __name__ == "__main__":
    print(json.dumps(status(), indent=2))
