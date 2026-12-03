"""Contract tests for the canonical Agriculture CORE domain packages."""
import importlib
import unittest
from pathlib import Path
PACKAGE="backend.core.global_ecosystem.global_core_ecosystem.global_agriculture_food_natural_resources_human_animal_core_ecosystem"
DOMAIN_IDS=["agriculture_and_farming","food_systems","natural_resources","water_and_irrigation","human_and_communities","animal_and_livestock","fisheries_and_aquaculture","climate_and_environment","research_and_knowledge","technology_and_innovation","trade_and_market_access","governance_and_standards"]
class DomainPackageTests(unittest.TestCase):
 def test_all_canonical_domains_have_standard_files(self):
  root=Path(__file__).resolve().parents[1]
  for domain_id in DOMAIN_IDS:
   folder=root/(domain_id+"_core_ecosystem")
   for filename in ("__init__.py","README.md","catalog.py","manager.py","manager.php"):
    self.assertTrue((folder/filename).is_file(),str(folder/filename))
 def test_manager_contract_and_subdomain_discovery(self):
  for domain_id in DOMAIN_IDS:
   module=importlib.import_module(f"{PACKAGE}.{domain_id}_core_ecosystem.manager")
   manager=module.get_manager()
   self.assertEqual(manager.status()["domain_id"],domain_id)
   self.assertGreaterEqual(len(manager.list_subdomains()),5)
   self.assertFalse(manager.status()["api_calls_enabled"])
if __name__=="__main__": unittest.main()
