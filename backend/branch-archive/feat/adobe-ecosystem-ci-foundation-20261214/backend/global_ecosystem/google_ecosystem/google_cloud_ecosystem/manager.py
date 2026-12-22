"""Cross-layer index for Google Cloud; the canonical CLOUD package owns product data."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def _read(name):
    with (ROOT / name).open("r", encoding="utf-8") as stream:
        return json.load(stream)

def get_catalog_scope():
    return _read("catalog_scope.json")

class GoogleCloudCrossLayerManager:
    def status(self):
        scope = get_catalog_scope()
        inventory = _read("layer_inventory.json")
        sources = _read("official_sources.json")
        repo_root = ROOT.parents[3]
        paths = {
            name: {"path": value, "exists": (repo_root / value).is_dir()}
            for name, value in scope.get("layer_paths", {}).items()
        }
        source_rows = sources.get("sources", []) if isinstance(sources, dict) else sources
        return {
            "provider": "Google Cloud",
            "role": "CROSS_LAYER_INDEX",
            "status": "metadata_index_ready",
            "layers": paths,
            "all_layer_paths_present": bool(paths) and all(item["exists"] for item in paths.values()),
            "official_documentation_reference_entries": inventory.get("official_documentation_reference_snapshot", {}).get("entry_count"),
            "official_documentation_categories": inventory.get("official_documentation_reference_snapshot", {}).get("category_count"),
            "commercial_catalog_headline": inventory.get("commercial_catalog_headline", {}).get("text"),
            "official_source_count": len(source_rows),
            "live_connection_verified": False,
            "resources_provisioned": False,
        }

if __name__ == "__main__":
    print(json.dumps(GoogleCloudCrossLayerManager().status(), indent=2))
