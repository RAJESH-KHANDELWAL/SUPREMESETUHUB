"""Bitbucket Pipelines Core metadata manager; no API transport."""
from __future__ import annotations
PRODUCT={"provider":"atlassian","product_id":"pipelines","product_name":"Bitbucket Pipelines","layer":"CORE","core_path":"backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_pipelines_core_ecosystem","live_connection_verified":False}
class AtlassianPipelinesCoreManager:
 def get_product(self): return dict(PRODUCT)
 def status(self): return {"success":True,**self.get_product()}
 def capabilities(self): return {"success":True,"product_id":PRODUCT["product_id"],"declared":[],"note":"Catalog metadata only; no remote capability is enabled."}
def get_manager(): return AtlassianPipelinesCoreManager()
__all__=["AtlassianPipelinesCoreManager","get_manager","PRODUCT"]
