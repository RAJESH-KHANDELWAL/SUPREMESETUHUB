"""Offline structural contracts for Global Database CORE and API packages."""
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CORE=ROOT/"core/global_ecosystem/global_core_ecosystem/global_database_core_ecosystem"
API=ROOT/"api/global_ecosystem/global_api_ecosystem/global_database_api_ecosystem"
CORE_MODULES=["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
API_MODULES=["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]
class GlobalDatabaseContracts(unittest.TestCase):
 def test_registry_counts_and_unique_provider_ids(self):
  c=json.loads((CORE/"provider_directory_registry.json").read_text(encoding="utf-8"))
  a=json.loads((API/"official_api_registry.json").read_text(encoding="utf-8"))
  ids=[p["provider_id"] for p in c["provider_records"]]
  self.assertEqual(c["provider_count"],len(ids)); self.assertEqual(len(ids),len(set(ids)))
  self.assertEqual(set(ids),{p["provider_id"] for p in a["providers"]})
  self.assertEqual(a["provider_reference_count"],len(a["providers"]))
  self.assertEqual(a["api_scope_policy"]["live_integrations_verified"],0)
 def test_every_core_provider_has_standard_package(self):
  c=json.loads((CORE/"provider_directory_registry.json").read_text(encoding="utf-8"))
  for p in c["provider_records"]:
   d=CORE/f'{p["provider_id"]}_database_core_ecosystem'
   for f in ("provider.json","README.md","manager.py","manager.php"): self.assertTrue((d/f).is_file(),f'{p["provider_id"]}:{f}')
   for m in CORE_MODULES:
    for f in ("module.json","manager.py","manager.php"): self.assertTrue((d/"modules"/m/f).is_file(),f'{p["provider_id"]}:{m}:{f}')
 def test_every_api_provider_has_standard_package_and_no_live_integration(self):
  a=json.loads((API/"official_api_registry.json").read_text(encoding="utf-8"))
  for p in a["providers"]:
   d=API/f'{p["provider_id"]}_database_api_ecosystem'
   for f in ("provider.json","README.md","manager.py","manager.php"): self.assertTrue((d/f).is_file(),f'{p["provider_id"]}:{f}')
   for m in API_MODULES:
    for f in ("module.json","manager.py","manager.php"): self.assertTrue((d/"modules"/m/f).is_file(),f'{p["provider_id"]}:{m}:{f}')
   self.assertEqual(p["integration_status"],"NOT_CONFIGURED")
if __name__=="__main__": unittest.main()
