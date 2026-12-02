"""Discover and validate the 36 API category packages from their manifests."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INVENTORY_PATH = ROOT / "category_inventory.json"

def inspect_category_packages() -> dict:
    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    categories = []
    missing = []
    for item in inventory["categories"]:
        base = ROOT / item["directory"]
        required = [base / "ecosystem_manifest.json", base / "ecosystem_config.py", base / "manager.py", base / "manager.php", base / "service.py", base / "__init__.py", base / "endpoints" / "__init__.py", base / "schemas" / "__init__.py", base / "services" / "__init__.py", base / "tests" / "__init__.py"]
        absent = [str(p.relative_to(ROOT)) for p in required if not p.is_file()]
        if absent:
            missing.extend(absent)
        try:
            manifest = json.loads((base / "ecosystem_manifest.json").read_text(encoding="utf-8"))
            categories.append({"directory": item["directory"], "ecosystem_id": manifest["ecosystem_id"], "category_name": manifest["category_name"], "status": "READY" if not absent else "INCOMPLETE"})
        except (OSError, ValueError, KeyError):
            categories.append({"directory": item["directory"], "status": "INVALID_MANIFEST"})
            missing.append(item["directory"] + "/ecosystem_manifest.json")
    return {"success": not missing and len(categories) == inventory["category_count"], "expected_count": inventory["category_count"], "count": len(categories), "missing_files": sorted(set(missing)), "categories": categories}
