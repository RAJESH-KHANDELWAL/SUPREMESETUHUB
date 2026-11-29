import unittest
from ..manager import get_manager

class HomemakerCoreTests(unittest.TestCase):
    def setUp(self):
        self.manager=get_manager()

    def test_catalog_has_direct_and_indirect_care(self):
        ids={item["id"] for item in self.manager.list_care_types()}
        self.assertTrue({"DIRECT_CARE","INDIRECT_CARE","CARE_COORDINATION"}.issubset(ids))

    def test_unpaid_and_paid_work_are_distinct_arrangements(self):
        arrangements=self.manager.catalog()["work_arrangements"]
        self.assertIn("unpaid",arrangements)
        self.assertIn("paid_employee",arrangements)

    def test_invalid_profile_is_rejected(self):
        errors=self.manager.validate_care_profile({"id":"x","name":"Example","care_type":"UNKNOWN","work_arrangement":"unpaid","source":"test"})
        self.assertIn("unsupported care_type",errors)

    def test_provider_record_requires_verification(self):
        record={"id":"p1","name":"Provider","care_type":"DIRECT_CARE","work_arrangement":"paid_employee","source":"test","is_provider_listing":True}
        self.assertIn("provider listings require verification_status",self.manager.validate_care_profile(record))

if __name__=="__main__":
    unittest.main()
