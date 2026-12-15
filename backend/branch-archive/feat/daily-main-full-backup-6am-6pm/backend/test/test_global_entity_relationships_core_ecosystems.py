"""Backend-level CORE entity relationships ecosystem contract tests."""

import json
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
ECOSYSTEM_ROOT = REPOSITORY_ROOT / "backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem"
REQUIRED_DIRECTORIES = ("model", "schema", "service", "event", "test")
REQUIRED_FILES = ("manager.py", "manager.php", "README.md", "ecosystem_manifest.json")


def test_core_entity_relationships_inventory_and_package_layout():
    inventory_path = ECOSYSTEM_ROOT / "category_inventory.json"
    assert inventory_path.is_file(), "Missing category_inventory.json"

    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    categories = inventory.get("categories", [])

    assert inventory.get("category_count") == 36
    assert len(categories) == 36
    assert len({item["directory"] for item in categories}) == 36

    for item in categories:
        package = ECOSYSTEM_ROOT / item["directory"]
        assert package.is_dir(), f"Missing package: {item['directory']}"

        for directory in REQUIRED_DIRECTORIES:
            assert (package / directory).is_dir(), f"{item['directory']}: missing {directory}/"

        for filename in REQUIRED_FILES:
            assert (package / filename).is_file(), f"{item['directory']}: missing {filename}"

        for directory in ("model", "schema", "service", "event"):
            assert (package / directory / "__init__.py").is_file()

        assert any((package / "test").glob("test_*.py")), f"{item['directory']}: no package Python tests"
