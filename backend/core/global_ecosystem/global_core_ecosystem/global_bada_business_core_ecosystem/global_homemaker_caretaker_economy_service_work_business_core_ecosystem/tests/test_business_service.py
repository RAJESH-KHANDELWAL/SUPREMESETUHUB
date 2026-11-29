import unittest
from ..manager import get_manager

class HomemakerBusinessTests(unittest.TestCase):
    def setUp(self):
        self.manager=get_manager()

    def test_service_lines_are_available(self):
        ids={item["id"] for item in self.manager.list_service_lines()}
        self.assertIn("HOUSEHOLD_SUPPORT",ids)
        self.assertIn("CHILDCARE",ids)

    def test_valid_offering_passes(self):
        offering={"id":"o1","provider_id":"p1","service_line_id":"HOUSEHOLD_SUPPORT","description":"Household cleaning","service_area":"Example locality","source":"verified-provider-record"}
        self.assertEqual([],self.manager.validate_service_offering(offering))

    def test_unknown_service_line_fails(self):
        offering={"id":"o1","provider_id":"p1","service_line_id":"UNKNOWN","description":"x","service_area":"y","source":"z"}
        self.assertIn("unsupported service_line_id",self.manager.validate_service_offering(offering))

    def test_public_listing_requires_verification(self):
        offering={"id":"o1","provider_id":"p1","service_line_id":"CHILDCARE","description":"x","service_area":"y","source":"z","is_public":True}
        self.assertIn("public offerings require verification_status",self.manager.validate_service_offering(offering))

if __name__=="__main__":
    unittest.main()
