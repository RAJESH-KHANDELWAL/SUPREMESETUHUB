"""Cross-layer index for Google Cloud; the CLOUD package owns the product catalogue."""
from __future__ import annotations
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parent

def get_catalog_scope():
    with (ROOT / "catalog_scope.json").open("r", encoding="utf-8") as stream:
        return json.load(stream)

class GoogleCloudCrossLayerManager:
    def status(self):
        data = get_catalog_scope()
        repo_root = ROOT.parents[3]
        paths = {name: {"path": value, "exists": (repo_root / value).is_dir()} for name, value in data["layer_paths"].items()}
        return {"provider":"Google Cloud","role":"CROSS_LAYER_INDEX","layers":paths,"all_layer_paths_present":all(item["exists"] for item in paths.values()),"live_connection_verified":False}
