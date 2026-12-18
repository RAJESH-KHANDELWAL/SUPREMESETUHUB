from __future__ import annotations
import json, unittest
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[7]
REGISTRY=ROOT/"backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/adobe_provider_api_ecosystem/official_sources.json"
class AdobeProviderApiRegistryTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.data=json.loads(REGISTRY.read_text(encoding="utf-8"))
 def test_provider_classification(self):
  self.assertEqual(self.data["provider"],"Adobe")
  self.assertEqual(self.data["classification"],"adobe_owned_public_api_catalog_metadata_only")
 def test_unique_official_source_ids(self):
  ids=[x["source_id"] for x in self.data["sources"]]
  self.assertTrue(ids); self.assertEqual(len(ids),len(set(ids)))
 def test_https_adobe_owned_sources(self):
  for source in self.data["sources"]:
   parsed=urlparse(source["url"]); host=(parsed.hostname or "").lower()
   self.assertEqual(parsed.scheme,"https")
   self.assertTrue(host=="adobe.com" or host.endswith(".adobe.com"),source["url"])
   self.assertEqual(source["owner"],"Adobe")
 def test_scope_and_limits_are_explicit(self):
  rules=" ".join(self.data["evidence_rules"]).lower()
  self.assertIn("not a complete machine-readable inventory",rules)
  self.assertIn("not proof of entitlement",rules)
 def test_expected_source_records(self):
  ids={x["source_id"] for x in self.data["sources"]}
  self.assertTrue({"adobe_developer_api_catalog","adobe_developer_console_api_services","adobe_experience_platform_api_reference"}.issubset(ids))
if __name__=="__main__": unittest.main()
