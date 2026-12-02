"""Top-level tests for GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM."""
from pathlib import Path
import importlib.util
import json

from ..category_loader import inspect_category_packages

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = json.loads(
    (ROOT / "category_inventory.json").read_text(encoding="utf-8")
)
CATEGORY_DIRS = [ROOT / item["directory"] for item in INVENTORY["categories"]]


def test_core_ecosystem_category_packages_match_the_inventory():
    assert len(CATEGORY_DIRS) == INVENTORY["category_count"]
    for folder in CATEGORY_DIRS:
        assert folder.is_dir()
        for filename in ("manager.py", "manager.php", "__init__.py", "README.md"):
            assert (folder / filename).is_file(), f"{folder.name}: missing {filename}"


def test_core_ecosystem_uses_canonical_category_package_layout():
    result = inspect_category_packages()
    assert result["success"] is True
    assert result["count"] == INVENTORY["category_count"]
    assert result["missing_files"] == []


def test_core_ecosystem_category_managers_are_metadata_only():
    for folder in CATEGORY_DIRS:
        spec = importlib.util.spec_from_file_location(
            f"core_manager_{folder.name}", folder / "manager.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        status = module.get_manager().status()
        assert status["name"].startswith("GLOBAL ")
        assert status["name"].endswith(" CORE ECOSYSTEM")
        assert status["live_connection_verified"] is False
        assert status["persistence_enabled"] is False
