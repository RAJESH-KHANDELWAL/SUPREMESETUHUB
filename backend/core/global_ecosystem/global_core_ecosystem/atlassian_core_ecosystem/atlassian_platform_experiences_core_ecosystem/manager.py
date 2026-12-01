"""Atlassian Platform Experiences Core metadata manager; lifecycle and platform classification only."""
from __future__ import annotations
PRODUCT={"provider":"atlassian","product_id":"platform_experiences","product_name":"Atlassian Platform Experiences","layer":"CORE","platform":"CLOUD_PLATFORM","lifecycle_status":"ATLAS_BRAND_RETIRED_FEATURES_MIGRATED","migration_complete_date":"2025-03-03","capabilities":["ATLASSIAN_HOME","GOALS","PROJECTS","TEAMS","TOPICS"],"core_path":"backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_platform_experiences_core_ecosystem","live_connection_verified":False}
class AtlassianPlatformExperiencesCoreManager:
 def get_product(self): return dict(PRODUCT)
 def status(self): return {"success":True,**self.get_product()}
 def capabilities(self): return {"success":True,"product_id":PRODUCT["product_id"],"declared":[],"note":"Catalog metadata only; no remote capability is enabled."}
def get_manager(): return AtlassianPlatformExperiencesCoreManager()
__all__=["AtlassianPlatformExperiencesCoreManager","get_manager","PRODUCT"]
