from __future__ import annotations

import importlib.util
import json
import importlib
from pathlib import Path
import sys
import unittest


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
API_ROOT = REPOSITORY_ROOT / "backend/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem"
CORE_ROOT = REPOSITORY_ROOT / "backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem"
sys.path.insert(0, str(REPOSITORY_ROOT))
COMPONENTS = {"models": "model", "schemas": "schema", "services": "service", "events": "event"}


def _read_inventory(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_manager(path: Path, module_name: str):
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise AssertionError(f"Cannot load manager: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class CanonicalEntityRelationshipPackageTests(unittest.TestCase):
    def test_api_and_core_inventory_are_complete_and_paired(self):
        api = _read_inventory(API_ROOT / "category_inventory.json")
        core = _read_inventory(CORE_ROOT / "category_inventory.json")
        self.assertEqual(api["category_count"], 36)
        self.assertEqual(core["category_count"], 36)
        self.assertEqual(len(api["categories"]), 36)
        self.assertEqual(len(core["categories"]), 36)
        core_names = {item["directory"] for item in core["categories"]}
        for item in api["categories"]:
            self.assertIn(item["core_directory"], core_names)

    def test_all_36_api_and_core_categories_have_canonical_components(self):
        api = _read_inventory(API_ROOT / "category_inventory.json")
        core = _read_inventory(CORE_ROOT / "category_inventory.json")
        pairs = [
            ("API", API_ROOT, item["directory"])
            for item in api["categories"]
        ] + [
            ("CORE", CORE_ROOT, item["directory"])
            for item in core["categories"]
        ]
        for ecosystem_type, ecosystem_root, category in pairs:
            for component, legacy in COMPONENTS.items():
                with self.subTest(ecosystem=ecosystem_type, category=category, component=component):
                    package = ecosystem_root / category / component
                    self.assertTrue((package / "__init__.py").is_file(), package)
                    self.assertTrue((package / "README.md").is_file(), package)
                    self.assertTrue((package / "manager.py").is_file(), package)
                    self.assertTrue((package / "manager.php").is_file(), package)
                    module = _load_manager(
                        package / "manager.py",
                        f"ger_{ecosystem_type.lower()}_{category}_{component}",
                    )
                    manager = module.get_manager()
                    status = manager.status()
                    self.assertEqual(status["ecosystem_type"], ecosystem_type)
                    self.assertEqual(status["category"], category)
                    self.assertEqual(status["component"], component)
                    self.assertFalse(status["persistence_enabled"])
                    self.assertFalse(status["live_integration_verified"])
                    legacy_package = manager.load_compatibility_module()
                    expected = ecosystem_root / category / legacy / "__init__.py"
                    self.assertEqual(Path(legacy_package.__file__).resolve(), expected.resolve())

    def test_master_architecture_manifests_declare_36_categories(self):
        for root, ecosystem_type in ((API_ROOT, "API"), (CORE_ROOT, "CORE")):
            manifest = _read_inventory(root / "architecture" / "architecture_manifest.json")
            self.assertEqual(manifest["ecosystem_type"], ecosystem_type)
            self.assertEqual(manifest["canonical_category_count"], 36)
            self.assertEqual(
                manifest["canonical_category_components"],
                ["models", "schemas", "services", "events"],
            )
            self.assertFalse(manifest["defaults"]["persistence_enabled"])


    def test_all_architecture_layers_are_integrated(self):
        api = importlib.import_module(
            "backend.api.global_ecosystem.global_api_ecosystem.global_entity_relationships_api_ecosystem.architecture.manager"
        ).get_manager().status()
        core = importlib.import_module(
            "backend.core.global_ecosystem.global_core_ecosystem.global_entity_relationships_core_ecosystem.architecture.manager"
        ).get_manager().status()
        self.assertEqual(api["component_count"], 24)
        self.assertEqual(core["component_count"], 24)
        self.assertTrue(api["success"])
        self.assertTrue(core["success"])
        self.assertFalse(api["persistence_enabled"])
        self.assertFalse(core["persistence_enabled"])


if __name__ == "__main__":
    unittest.main()
