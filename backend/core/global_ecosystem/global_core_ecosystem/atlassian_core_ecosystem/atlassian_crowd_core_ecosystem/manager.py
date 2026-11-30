"""Crowd Core metadata manager; lifecycle and platform classification only."""
from __future__ import annotations
PRODUCT={"provider":"atlassian","product_id":"crowd","product_name":"Crowd","layer":"CORE","platform":"DATA_CENTER","lifecycle_status":"DATA_CENTER_SALES_CLOSED_SUPPORT_END_SCHEDULED","new_customer_sales_end_date":"2026-03-30","end_of_support_date":"2029-03-28","core_path":"backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_crowd_core_ecosystem","live_connection_verified":False}
class AtlassianCrowdCoreManager:
 def get_product(self): return dict(PRODUCT)
 def status(self): return {"success":True,**self.get_product()}
 def capabilities(self): return {"success":True,"product_id":PRODUCT["product_id"],"declared":[],"note":"Catalog metadata only; no remote capability is enabled."}
def get_manager(): return AtlassianCrowdCoreManager()
__all__=["AtlassianCrowdCoreManager","get_manager","PRODUCT"]
