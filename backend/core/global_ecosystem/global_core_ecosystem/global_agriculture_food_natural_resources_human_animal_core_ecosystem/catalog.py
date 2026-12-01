"""Canonical catalog metadata for the global Agriculture/Food CORE."""
from .domain_catalog import list_domains
from .official_domain_catalog import get_official_inventory
from .institution_standards_catalog import get_register_summary
CATALOG = {
 "ecosystem_id":"GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM",
 "name":"GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL CORE ECOSYSTEM",
 "subject_name":"GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL",
 "api_ecosystem_id":"GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-API-ECOSYSTEM",
 "version":"1.2.0","status":"REGISTERED","layer":"GLOBAL_CORE","parent_id":"GLOBAL-CORE-ECOSYSTEM",
 "business_layer_id":"GLOBAL-BADA-BUSINESS-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM",
 "domains":list_domains(),"domain_count":12,"official_source_inventory":get_official_inventory(),
 "official_registers":get_register_summary(),
 "capabilities":["DOMAIN_TAXONOMY","OFFICIAL_SOURCE_INVENTORY","INSTITUTION_REGISTER","STANDARDS_REGISTER","METADATA_DISCOVERY","POLICY_CLASSIFICATION","DEPENDENCY_METADATA"],
 "live_data_verified":False,"provider_connections_verified":False}
def get_catalog():
 return {**CATALOG,"domains":[dict(x) for x in CATALOG["domains"]],
         "official_source_inventory":get_official_inventory(),"official_registers":get_register_summary(),
         "capabilities":list(CATALOG["capabilities"])}
