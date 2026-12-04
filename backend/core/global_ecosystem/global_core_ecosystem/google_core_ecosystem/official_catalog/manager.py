"""Canonical source-attributed Google product catalogue facade."""
from __future__ import annotations
from typing import Any
from ..official_directory_catalog import get_catalog as products_directory
from ..google_cloud_official_catalog import get_catalog as cloud_directory
SOURCES={"products":"https://about.google/products/","cloud":"https://cloud.google.com/products","cloud_docs":"https://docs.cloud.google.com/docs/product-list","developers":"https://developers.google.com/products"}
class GoogleOfficialCatalogManager:
 PROVIDER="GOOGLE"; LAYER="CORE"; SCHEMA_VERSION="2.0.0"
 def list_catalogs(self):
  return {"provider":self.PROVIDER,"layer":self.LAYER,"schema_version":self.SCHEMA_VERSION,"catalogs":[{"catalog_id":"google_products_directory",**products_directory()},{"catalog_id":"google_cloud_documentation_product_list",**cloud_directory()}],"official_sources":dict(SOURCES),"is_exhaustive_master_catalog":False,"live_fetch_performed":False}
 def list_products(self):
  rows={}
  for cat in self.list_catalogs()["catalogs"]:
   for name in cat["products"]:
    key=" ".join(name.casefold().split())
    row=rows.setdefault(key,{"product_id":"google:"+key.replace(" ","-"),"provider":"GOOGLE","display_name":name,"source_catalogs":[],"source_urls":[],"api_status":"NOT_ASSESSED","regional_availability":"NOT_ASSESSED","lifecycle_status":"NOT_ASSESSED"})
    row["source_catalogs"].append(cat["catalog_id"]); row["source_urls"].append(cat["source_url"])
  return sorted(rows.values(),key=lambda x:x["display_name"].casefold())
 def get_product(self,needle):
  q=needle.strip().casefold()
  return next((x for x in self.list_products() if x["product_id"].casefold()==q or x["display_name"].casefold()==q),None) if q else None
 def status(self):
  return {"provider":self.PROVIDER,"layer":self.LAYER,"catalog_count":2,"product_record_count":len(self.list_products()),"coverage":"MULTI_SOURCE_PARTIAL_NOT_SINGLE_MASTER","live_fetch_performed":False,"live_connection_verified":False}
