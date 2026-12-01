import unittest
from pathlib import Path
from ..catalog import list_api_providers, get_api_provider, list_api_families, get_api_family, get_api_inventory_summary
from ..manager import get_manager
class AgricultureApiCatalogTests(unittest.TestCase):
 def test_official_providers_are_unique_and_documented(self):
  items=list_api_providers(); slugs=[x["slug"] for x in items]
  self.assertGreaterEqual(len(items),14); self.assertEqual(len(slugs),len(set(slugs)))
  self.assertTrue(all(x["docs"].startswith("https://") for x in items))
 def test_provider_and_family_lookup(self):
  self.assertEqual(get_api_provider("FAOSTAT")["slug"],"faostat")
  self.assertEqual(get_api_provider("un-comtrade")["slug"],"un_comtrade")
  self.assertEqual(get_api_provider("usda-fooddata-central")["slug"],"usda_fooddata_central")
  self.assertEqual(get_api_provider("eurostat-sdmx")["slug"],"eurostat_sdmx")
  self.assertEqual(get_api_family("gbif","species-and-taxonomy")["provider_slug"],"gbif")
  self.assertIsNone(get_api_family("unknown","unknown"))
 def test_family_inventory_and_core_domain_mapping(self):
  items=list_api_families(); keys=[(x["provider_slug"],x["family_slug"]) for x in items]
  self.assertGreaterEqual(len(items),55); self.assertEqual(len(keys),len(set(keys)))
  valid={"agriculture_and_farming","food_systems","natural_resources","water_and_irrigation","human_and_communities","animal_and_livestock","fisheries_and_aquaculture","climate_and_environment","research_and_knowledge","technology_and_innovation","trade_and_market_access","governance_and_standards"}
  self.assertTrue(all(set(p["domains"]).issubset(valid) for p in list_api_providers()))
 def test_manager_reports_documented_not_live(self):
  m=get_manager(); self.assertEqual(m.inventory_summary()["provider_count"],14)
  self.assertFalse(m.status()["runtime_verified"]); self.assertFalse(m.status()["requests_enabled"])
 def test_provider_package_contract(self):
  root=Path(__file__).resolve().parents[1]
  for item in list_api_providers():
   folder=root/(item["slug"]+"_api_ecosystem")
   for name in ("__init__.py","README.md","manager.py","manager.php","service.py"):
    self.assertTrue((folder/name).is_file(),str(folder/name))
if __name__=="__main__": unittest.main()

class NewProviderPackageTests(unittest.TestCase):
 def test_new_provider_packages(self):
  root=Path(__file__).resolve().parents[1]
  for slug in ("usda_nass_quick_stats","usda_fooddata_central","noaa_ncei_climate","eurostat_sdmx"):
   folder=root/(slug+"_api_ecosystem")
   for filename in ("__init__.py","README.md","manager.py","manager.php","service.py"):
    self.assertTrue((folder/filename).is_file(),str(folder/filename))
