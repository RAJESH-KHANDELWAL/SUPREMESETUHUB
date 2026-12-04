"""Tests for Google's official Discovery Directory and document parser."""
import unittest
from .manager import GoogleOfficialAPICatalogManager, normalize_discovery_directory, normalize_discovery_document
class Tests(unittest.TestCase):
 def test_directory_fields_and_dedup(self):
  item={"id":"drive:v3","name":"drive","version":"v3","title":"Drive API","discoveryRestUrl":"https://www.googleapis.com/discovery/rest?version=v3","documentationLink":"https://developers.google.com/drive/api","preferred":True,"labels":["limited_availability"]}
  rows=normalize_discovery_directory({"items":[item,item]}); self.assertEqual(len(rows),1)
  self.assertEqual(rows[0]["api_id"],"drive:v3"); self.assertEqual(rows[0]["labels"],["limited_availability"])
  self.assertFalse(rows[0]["live_connection_verified"])
 def test_document_includes_top_level_and_nested_methods_scopes_and_schemas(self):
  doc={"id":"drive:v3","name":"drive","version":"v3","auth":{"oauth2":{"scopes":{"scope.read":{"description":"read"}}}},"methods":{"get":{"httpMethod":"GET"}},"resources":{"files":{"methods":{"list":{"httpMethod":"GET"}},"resources":{"comments":{"methods":{"list":{"httpMethod":"GET"}}}}}},"schemas":{"File":{"type":"object"}}}
  x=normalize_discovery_document(doc); self.assertEqual(x["method_count"],3); self.assertEqual(x["schema_count"],1); self.assertEqual(x["auth_scopes"][0]["scope"],"scope.read")
 def test_rejects_invalid_document(self):
  with self.assertRaises(ValueError): GoogleOfficialAPICatalogManager().inspect_api({"name":"drive"})
if __name__=="__main__": unittest.main()
