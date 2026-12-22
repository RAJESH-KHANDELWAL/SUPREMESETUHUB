"""Fisheye Core metadata manager; lifecycle and platform classification only."""
from __future__ import annotations
PRODUCT={"provider":"atlassian","product_id":"fisheye","product_name":"Fisheye","layer":"CORE","platform":"DATA_CENTER","lifecycle_status":"END_OF_SALE_END_OF_SUPPORT_SCHEDULED","end_of_sales_date":"2025-05-13","end_of_support_date":"2028-05-15","migration_targets":["BITBUCKET"],"core_path":"backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_fisheye_core_ecosystem","live_connection_verified":False}
class AtlassianFisheyeCoreManager:
 def get_product(self): return dict(PRODUCT)
 def status(self): return {"success":True,**self.get_product()}
 def capabilities(self): return {"success":True,"product_id":PRODUCT["product_id"],"declared":[],"note":"Catalog metadata only; no remote capability is enabled."}
def get_manager(): return AtlassianFisheyeCoreManager()
__all__=["AtlassianFisheyeCoreManager","get_manager","PRODUCT"]
