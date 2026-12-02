"""Repository-level contract tests for Entity Relationships CORE and API."""

import json
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
ECOSYSTEMS = {
    "CORE": REPOSITORY_ROOT
    / "backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem",
    "API": REPOSITORY_ROOT
    / "backend/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem",
}
REQUIRED_PACKAGE_DIRECTORIES = ("model", "schema", "service", "event", "test")
REQUIRED_PACKAGE_FILES = ("manager.py", "manager.php", "README.md", "ecosystem_manifest.json")


@pytest.mark.parametrize("ecosystem_name,ecosystem_root", ECOSYSTEMS.items())
def test_entity_relationships_ecosystem_inventory_and_package_layout(ecosystem_name, ecosystem_root):
    inventory_path = ecosystem_root / "category_inventory.json"
    assert inventory_path.is_file(), f"{ecosystem_name}: missing category_inventory.json"

    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    categories = inventory.get("categories", [])

    assert inventory.get("category_count") == 36
    assert len(categories) == 36
    assert len({item["directory"] for item in categories}) == 36

    for item in categories:
        package = ecosystem_root / item["directory"]
        assert package.is_dir(), f"{ecosystem_name}: missing package {item['directory']}"

        for directory in REQUIRED_PACKAGE_DIRECTORIES:
            assert (package / directory).is_dir(), f"{ecosystem_name}/{item['directory']}: missing {directory}/"

        for filename in REQUIRED_PACKAGE_FILES:
            assert (package / filename).is_file(), f"{ecosystem_name}/{item['directory']}: missing {filename}"

        assert (package / "model/__init__.py").is_file()
        assert (package / "schema/__init__.py").is_file()
        assert (package / "service/__init__.py").is_file()
        assert (package / "event/__init__.py").is_file()
        assert any((package / "test").glob("test_*.py")), f"{ecosystem_name}/{item['directory']}: no package tests"
