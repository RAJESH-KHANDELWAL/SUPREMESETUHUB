import unittest
from backend.core.global_ecosystem.global_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_core_ecosystem.manager import get_manager
from backend.core.global_ecosystem.global_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_core_ecosystem.domain_catalog import validate_domains
class ExpandedCoreCoverageTests(unittest.TestCase):
 def test_expanded_taxonomy_has_unique_ids(self): self.assertTrue(validate_domains()["valid"])
 def test_expanded_domain_coverage(self):
  m=get_manager()
  for key in ("business_ownership","business_governance","business_finance","accounting_bookkeeping","cash_flow_working_capital","human_resources_people","sales_business_development","ecommerce_marketplaces","export_import_trade","manufacturing_industrial_enterprise","healthcare_enterprise","education_training_enterprise","real_estate_construction_enterprise","energy_environment_enterprise","technology_software_enterprise","sustainability_esg","mergers_acquisitions","business_valuation_exit","business_education_capacity","automation_process_digitalization","business_dispute_resolution"):
   self.assertIsNotNone(m.get_domain(key),key)
 def test_catalog_count_tracks_domain_inventory(self):
  m=get_manager(); self.assertEqual(m.catalog()["domain_count"],len(m.list_domains()))

 def test_bharat_and_global_world_views_cover_every_domain(self):
  from backend.core.global_ecosystem.global_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_core_ecosystem.domain_catalog import list_scoped_domains
  from backend.core.global_ecosystem.global_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_core_ecosystem.domain_catalog import list_domains
  scoped=list_scoped_domains(); self.assertEqual(len(scoped),len(list_domains())*2)
  self.assertEqual({x["scope_id"] for x in scoped},{"bharat","global_world"})
  self.assertIsNotNone(next((x for x in scoped if x["scoped_domain_id"]=="bharat_msme"),None))
  self.assertIsNotNone(next((x for x in scoped if x["scoped_domain_id"]=="global_world_sme"),None))

 def test_geography_registry_seeds_bharat_states_and_validates_hierarchy(self):
  from backend.core.global_ecosystem.global_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_core_ecosystem.domain_catalog import get_geographic_registry, INDIA_STATES_AND_UTS
  registry=get_geographic_registry(); self.assertTrue(registry.validate()["valid"])
  self.assertEqual(len(registry.children("india")),len(INDIA_STATES_AND_UTS))
  self.assertEqual(registry.get("global_world")["level"],"world")
  self.assertIn("REQUIRES_AUTHORITATIVE_GAZETTEER_IMPORT",registry.coverage()["district_city_village_and_world_country_data"])
 def test_geography_registry_imports_nested_global_and_local_places(self):
  from backend.core.global_ecosystem.global_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_core_ecosystem.domain_catalog import get_geographic_registry
  registry=get_geographic_registry([{"location_id":"in-rj-district-demo","name":"Demo District","level":"district_county","parent_id":"in-rajasthan","scope_id":"bharat"},{"location_id":"in-rj-city-demo","name":"Demo City","level":"city_town_municipality","parent_id":"in-rj-district-demo","scope_id":"bharat"}])
  self.assertEqual(registry.get("in-rj-city-demo")["parent_id"],"in-rj-district-demo")

 def test_each_location_exposes_all_domains_and_services(self):
  from backend.core.global_ecosystem.global_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_core_ecosystem.domain_catalog import get_geographic_registry, list_domains
  from backend.core.global_ecosystem.global_core_ecosystem.global_bada_business_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_service_work_business_core_ecosystem.manager import get_manager as get_business_manager
  result=get_geographic_registry().enterprise_coverage("in-rajasthan")
  self.assertEqual(len(result["domains"]),len(list_domains()))
  self.assertEqual(len(result["services_work_business"]),len(get_business_manager().list_services()))

 def test_geography_registry_rejects_invalid_parent_level(self):
  from backend.core.global_ecosystem.global_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_core_ecosystem.domain_catalog import get_geographic_registry
  registry=get_geographic_registry()
  with self.assertRaisesRegex(ValueError,"INVALID_GEOGRAPHIC_PARENT_LEVEL"):
   registry.add({"location_id":"invalid-city","name":"Invalid City","level":"city_town_municipality","parent_id":"india","scope_id":"bharat"})

 def test_geography_registry_rejects_duplicate_import_ids(self):
  from backend.core.global_ecosystem.global_core_ecosystem.global_msme_sme_startup_solo_preneur_solo_preneurship_business_men_business_women_women_preneur_women_preneurship_men_preneur_men_preneurship_entrepreneur_entrepreneurship_research_innovation_import_export_core_ecosystem.domain_catalog import get_geographic_registry
  row={"location_id":"in-duplicate-demo","name":"Demo District","level":"district_county","parent_id":"in-rajasthan","scope_id":"bharat"}
  with self.assertRaisesRegex(ValueError,"LOCATION_ID_MISSING_OR_DUPLICATE"):
   get_geographic_registry([row,row])
