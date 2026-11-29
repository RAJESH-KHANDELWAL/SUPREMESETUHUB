from __future__ import annotations
import unittest
from ..manager import get_catalog, get_manager

class GlobalCoreSportsRegistrationTests(unittest.TestCase):
    def test_sports_core_and_business_are_in_parent_catalog(self):
        records=get_catalog()
        by_id={item["ecosystem_id"]:item for item in records}
        self.assertIn("GLOBAL-SPORTS-CORE-ECOSYSTEM",by_id)
        self.assertIn("GLOBAL-SPORTS-SERVICE-WORK-BUSINESS-CORE-ECOSYSTEM",by_id)

    def test_parent_links_are_canonical(self):
        records={item["ecosystem_id"]:item for item in get_catalog()}
        self.assertEqual(records["GLOBAL-SPORTS-CORE-ECOSYSTEM"]["parent_id"],"GLOBAL-CORE-ECOSYSTEM")
        self.assertEqual(records["GLOBAL-SPORTS-SERVICE-WORK-BUSINESS-CORE-ECOSYSTEM"]["parent_id"],"GLOBAL-BADA-BUSINESS-CORE-ECOSYSTEM")
        self.assertEqual(records["GLOBAL-SPORTS-SERVICE-WORK-BUSINESS-CORE-ECOSYSTEM"]["metadata"]["global_core_dependency"],"GLOBAL-SPORTS-CORE-ECOSYSTEM")

    def test_global_registry_initializes_with_sports_records(self):
        manager=get_manager()
        self.assertTrue(manager.exists("GLOBAL-SPORTS-CORE-ECOSYSTEM"))
        self.assertTrue(manager.exists("GLOBAL-SPORTS-SERVICE-WORK-BUSINESS-CORE-ECOSYSTEM"))

if __name__=="__main__":
    unittest.main()
