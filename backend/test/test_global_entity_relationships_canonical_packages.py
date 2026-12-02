from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
ECOSYSTEM_ROOTS = {
    "API": REPOSITORY_ROOT
    / "backend/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem"
    / "adult_affiliate_referral_relationships_ecosystem",
    "CORE": REPOSITORY_ROOT
    / "backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem"
    / "adult_affiliate_referral_relationships_core_ecosystem",
}
COMPONENTS = ("models", "schemas", "services", "events")


class CanonicalEntityRelationshipPackageTests(unittest.TestCase):
    def test_canonical_managers_and_legacy_loaders(self):
        for ecosystem_type, root in ECOSYSTEM_ROOTS.items():
            for component in COMPONENTS:
                with self.subTest(ecosystem_type=ecosystem_type, component=component):
                    manager_path = root / component / "manager.py"
                    php_manager_path = root / component / "manager.php"
                    self.assertTrue(manager_path.is_file(), manager_path)
                    self.assertTrue(php_manager_path.is_file(), php_manager_path)

                    module_name = f"test_{ecosystem_type.lower()}_{component}_manager"
                    spec = importlib.util.spec_from_file_location(module_name, manager_path)
                    self.assertIsNotNone(spec)
                    self.assertIsNotNone(spec.loader)
                    manager_module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(manager_module)

                    manager = manager_module.get_manager()
                    status = manager.status()
                    self.assertTrue(status["success"])
                    self.assertEqual(status["component"], component)
                    self.assertEqual(status["ecosystem_type"], ecosystem_type)

                    legacy_package = manager.load_compatibility_module()
                    expected_init = root / manager_module.LEGACY_MODULE / "__init__.py"
                    self.assertEqual(Path(legacy_package.__file__).resolve(), expected_init.resolve())


if __name__ == "__main__":
    unittest.main()
