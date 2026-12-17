"""Top-level tests for GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM."""
from pathlib import Path
import importlib.util
import json
import sys
import types

from ..category_loader import inspect_category_packages

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = json.loads(
    (ROOT / "category_inventory.json").read_text(encoding="utf-8")
)
CATEGORY_DIRS = [ROOT / item["directory"] for item in INVENTORY["categories"]]


def load_category_manager(folder: Path):
    """Load a category manager without executing legacy package __init__.py."""
    package_name = f"_core_category_{folder.name}"
    package = types.ModuleType(package_name)
    package.__path__ = [str(folder)]
    package.__package__ = package_name
    sys.modules[package_name] = package

    module_name = f"{package_name}.manager"
    spec = importlib.util.spec_from_file_location(module_name, folder / "manager.py")
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load manager: {folder / 'manager.py'}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


def test_core_ecosystem_has_38_category_packages():
    assert INVENTORY["category_count"] == 38
    assert len(CATEGORY_DIRS) == 38
    assert len({folder.name for folder in CATEGORY_DIRS}) == 38
    assert all(folder.is_dir() for folder in CATEGORY_DIRS)


def test_core_ecosystem_uses_google_style_singular_package_folders():
    result = inspect_category_packages()
    assert result["success"] is True
    assert result["count"] == INVENTORY["category_count"]
    assert result["missing_files"] == []


def test_core_ecosystem_category_managers_are_metadata_only():
    assert len(CATEGORY_DIRS) == 38
    for folder in CATEGORY_DIRS:
        module = load_category_manager(folder)
        status = module.get_manager().status()
        assert status["name"].startswith("GLOBAL ")
        assert status["name"].endswith(" CORE ECOSYSTEM")
        assert status["live_connection_verified"] is False
        assert status["persistence_enabled"] is False
