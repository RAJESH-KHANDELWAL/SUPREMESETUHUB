"""Tests for the 38 registered CORE category packages.

The inventory is authoritative for package membership. The parent directory also
contains architecture, legacy and compatibility folders, so filesystem-wide
manager discovery must not be used as a category count.
"""
from pathlib import Path
import importlib
import importlib.util
import json
import sys
import types
import unittest

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = json.loads((ROOT / "category_inventory.json").read_text(encoding="utf-8"))
CATEGORY_DIRS = [ROOT / item["directory"] for item in INVENTORY["categories"]]


def load_category_manager(folder: Path):
    """Load manager with package-relative imports, bypassing legacy __init__.py."""
    package_name = f"_relationship_category_{folder.name}"
    package = types.ModuleType(package_name)
    package.__path__ = [str(folder)]
    package.__package__ = package_name
    sys.modules[package_name] = package

    module_name = f"{package_name}.manager"
    spec = importlib.util.spec_from_file_location(
        module_name, folder / "manager.py"
    )
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load manager: {folder / 'manager.py'}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


class SubmoduleContractTests(unittest.TestCase):
    def test_inventory_has_exactly_38_complete_category_packages(self):
        self.assertEqual(INVENTORY["category_count"], 38)
        self.assertEqual(len(CATEGORY_DIRS), 38)
        self.assertEqual(len({path.name for path in CATEGORY_DIRS}), 38)
        required = (
            "ecosystem_manifest.json", "ecosystem_config.py", "__init__.py",
            "manager.py", "manager.php", "service.py",
            "model/__init__.py", "schema/__init__.py",
            "service/__init__.py", "event/__init__.py", "test/__init__.py",
        )
        for folder in CATEGORY_DIRS:
            with self.subTest(folder=folder.name):
                for relative in required:
                    self.assertTrue((folder / relative).is_file(),
                                    f"missing {relative} in {folder.name}")

    def test_all_registered_category_managers_expose_read_only_metadata(self):
        ecosystem_ids = []
        for folder in CATEGORY_DIRS:
            with self.subTest(folder=folder.name):
                module = load_category_manager(folder)
                manager = module.get_manager()
                status = manager.status()
                self.assertTrue(status.get("success"), status)
                self.assertFalse(status.get("live_connection_verified", False))
                self.assertFalse(status.get("persistence_enabled", False))
                self.assertFalse(status.get("write_api_enabled", False))
                ecosystem_id = status.get("ecosystem_id")
                if ecosystem_id:
                    self.assertTrue(ecosystem_id.startswith("GLOBAL-"))
                    self.assertTrue(ecosystem_id.endswith("-CORE-ECOSYSTEM"))
                    ecosystem_ids.append(ecosystem_id)
                self.assertTrue(manager.catalog())
        self.assertEqual(len(ecosystem_ids), len(set(ecosystem_ids)))

    def test_shared_relationship_policy_requires_evidence_for_verified_records(self):
        import sys
        sys.path.insert(0, str(ROOT.parent))
        from global_entity_relationships_core_ecosystem.policy import (
            RelationshipPolicy, RelationshipPolicyError,
        )
        record = {
            "relationship_id": "r",
            "source_entity_id": "a",
            "target_entity_id": "b",
            "relationship_type": "affiliated_with",
            "verification_status": "VERIFIED",
            "source_urls": [],
        }
        with self.assertRaises(RelationshipPolicyError):
            RelationshipPolicy.validate(record)
        record["source_urls"] = ["https://example.org/evidence"]
        self.assertTrue(RelationshipPolicy.validate(record))


if __name__ == "__main__":
    unittest.main()
