import unittest
from ..manager import get_manager
class RealEstateBusinessTests(unittest.TestCase):
 def setUp(self): self.manager=get_manager()
 def test_business_lines_exist(self):
  ids={x["id"] for x in self.manager.list_business_lines()}; self.assertIn("BROKERAGE_CONSULTANCY",ids); self.assertIn("PROPERTY_MANAGEMENT",ids)
 def test_invalid_business_line_fails(self):
  r={"id":"x","business_line_id":"UNKNOWN","provider_id":"p","jurisdiction":"IN-RJ","source":"test","verification_status":"unverified"}
  self.assertIn("unsupported business_line_id",self.manager.validate_offering(r))
 def test_rera_number_required_when_applicable(self):
  r={"id":"x","business_line_id":"BROKERAGE_CONSULTANCY","provider_id":"p","jurisdiction":"IN-RJ","source":"test","verification_status":"verified","rera_applicability":"applicable"}
  self.assertIn("RERA registration number required when marked applicable",self.manager.validate_offering(r))
 def test_public_listing_must_be_verified(self):
  r={"id":"x","business_line_id":"PROPERTY_MANAGEMENT","provider_id":"p","jurisdiction":"IN-RJ","source":"test","verification_status":"pending","is_public":True}
  self.assertIn("public offerings require verified status",self.manager.validate_offering(r))
if __name__=="__main__": unittest.main()
