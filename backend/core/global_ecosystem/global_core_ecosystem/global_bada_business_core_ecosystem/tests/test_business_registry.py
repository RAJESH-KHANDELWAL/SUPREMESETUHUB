from __future__ import annotations
import unittest
from ..catalog import BUSINESS_ECOSYSTEMS, get_catalog
from ..manager import get_manager

class GlobalBadaBusinessRegistryTests(unittest.TestCase):
    def test_all_child_folders_are_registered_once(self):
        catalog=get_catalog()
        self.assertEqual(catalog["child_ecosystem_count"],24)
        names=[item["package_name"] for item in BUSINESS_ECOSYSTEMS]
        self.assertEqual(len(names),len(set(names)))

    def test_sports_business_maps_to_sports_core(self):
        item=get_manager().get_ecosystem("GLOBAL_SPORTS_BUSINESS")
        self.assertIsNotNone(item)
        self.assertEqual(item["core_dependencies"],["global_sports_core_ecosystem"])

    def test_runtime_status_is_discovered_from_files(self):
        items=get_manager().list_ecosystems()
        self.assertEqual(len(items),24)
        self.assertTrue(all("implementation_status" in item for item in items))

    def test_unknown_ecosystem_returns_none(self):
        self.assertIsNone(get_manager().get_ecosystem("NOT_A_REAL_ECOSYSTEM"))

if __name__=="__main__":
    unittest.main()
