import unittest
from ..manager import get_manager
class RealEstateCoreTests(unittest.TestCase):
 def setUp(self): self.manager=get_manager()
 def test_catalog_has_asset_and_lifecycle_taxonomy(self):
  c=self.manager.catalog(); self.assertIn("residential",c["asset_types"]); self.assertIn("property_management",c["lifecycle_stages"])
 def test_invalid_asset_type_is_rejected(self):
  r={"id":"a1","name":"Example","asset_type":"spaceship","jurisdiction":"IN-RJ","source":"test","verification_status":"unverified"}
  self.assertIn("unsupported asset_type",self.manager.validate_asset_record(r))
 def test_provenance_is_required(self):
  self.assertIn("missing required field: source",self.manager.validate_asset_record({"id":"a","name":"x","asset_type":"land_or_plot","jurisdiction":"IN-RJ","verification_status":"unverified"}))
if __name__=="__main__": unittest.main()
