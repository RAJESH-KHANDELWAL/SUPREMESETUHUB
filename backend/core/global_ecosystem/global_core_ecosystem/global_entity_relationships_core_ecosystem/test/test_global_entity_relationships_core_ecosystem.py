"""Top-level tests for GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM."""
from pathlib import Path
import importlib.util

from ..category_loader import inspect_category_packages

ROOT = Path(__file__).resolve().parents[1]


def test_core_ecosystem_has_38_category_packages():
    categories = [
        p for p in ROOT.iterdir()
        if p.is_dir() and p.name not in {"test", "data"}
        and (p / "manager.py").is_file()
        and (p / "manager.php").is_file()
        and (p / "__init__.py").is_file()
        and (p / "README.md").is_file()
    ]
    assert len(categories) == 38


def test_core_ecosystem_uses_google_style_singular_package_folders():
    result = inspect_category_packages()
    assert result["success"] is True
    assert result["count"] == 38
    assert result["missing_files"] == []


def test_core_ecosystem_category_managers_are_metadata_only():
    categories = [
        p for p in ROOT.iterdir()
        if p.is_dir() and p.name not in {"test", "data"}
        and (p / "manager.py").is_file()
    ]
    assert len(categories) == 38
    for folder in categories:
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
