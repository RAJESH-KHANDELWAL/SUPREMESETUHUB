"""Canonical Global Education Learning Training CORE catalog."""
from .domain_catalog import list_domains
from .taxonomy_service import get_taxonomy_summary
CATALOG={"ecosystem_id":"GLOBAL-EDUCATION-LEARNING-TRAINING-CORE-ECOSYSTEM","name":"GLOBAL EDUCATION LEARNING TRAINING CORE ECOSYSTEM","version":"2.0.0","status":"CATALOG_READY","layer":"GLOBAL_CORE","parent_id":"GLOBAL-CORE-ECOSYSTEM","domains":list_domains(),"capabilities":["CANONICAL_EDUCATION_TAXONOMY","DOMAIN_AND_SUBDOMAIN_DISCOVERY","LEARNING_LIFECYCLE_CLASSIFICATION","DELIVERY_MODE_CLASSIFICATION","ASSESSMENT_CLASSIFICATION","QUALIFICATION_METADATA","INSTITUTION_TYPE_CLASSIFICATION","COMPETENCY_DISCOVERY","BHARAT_AND_GLOBAL_FRAMEWORK_REFERENCES","A_TO_Z_DISCOVERY"],"execution_enabled":False,"live_data_verified":False}
def get_catalog():
    return {**CATALOG,"domains":[dict(x) for x in CATALOG["domains"]],"capabilities":list(CATALOG["capabilities"]),"summary":get_taxonomy_summary()}
