"""Discover and validate CORE category packages using the singular package layout."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INVENTORY_PATH = ROOT / "category_inventory.json"


def inspect_category_packages() -> dict:
    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    categories = []
    missing = []

    required_relative_paths = (
        "ecosystem_manifest.json",
        "ecosystem_config.py",
        "__init__.py",
        "manager.py",
        "manager.php",
        "service.py",
        "authentication/__init__.py",
        "capabilities/__init__.py",
        "docs/__init__.py",
        "event/__init__.py",
        "lifecycle/__init__.py",
        "model/__init__.py",
        "schema/__init__.py",
        "security/__init__.py",
        "service/__init__.py",
        "test/__init__.py",
    )

    for item in inventory["categories"]:
        base = ROOT / item["directory"]
        absent = [
            str((base / relative).relative_to(ROOT))
            for relative in required_relative_paths
            if not (base / relative).is_file()
        ]
        if absent:
            missing.extend(absent)

        try:
            manifest = json.loads(
                (base / "ecosystem_manifest.json").read_text(encoding="utf-8")
            )
            categories.append(
                {
                    "directory": item["directory"],
                    "ecosystem_id": manifest["ecosystem_id"],
                    "category_name": manifest["category_name"],
                    "status": "READY" if not absent else "INCOMPLETE",
                }
            )
        except (OSError, ValueError, KeyError):
            categories.append(
                {"directory": item["directory"], "status": "INVALID_MANIFEST"}
            )
            missing.append(item["directory"] + "/ecosystem_manifest.json")

    expected_count = inventory["category_count"]
    return {
        "success": not missing and len(categories) == expected_count,
        "expected_count": expected_count,
        "count": len(categories),
        "missing_files": sorted(set(missing)),
        "categories": categories,
    }
