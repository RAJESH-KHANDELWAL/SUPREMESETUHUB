"""Database-agnostic relational metadata schema and repository contract."""
from __future__ import annotations
from typing import Any
GOOGLE_CATALOG_SCHEMA={"schema_version":"1.0.0","tables":{"catalog_snapshots":{"primary_key":["provider","snapshot_id"],"columns":["schema_version","captured_at","payload_sha256","product_count","api_count","relationship_count"]},"catalog_sources":{"primary_key":["provider","snapshot_id","source_url"],"columns":["source_type","observed_at","source_revision"]},"google_products":{"primary_key":["provider","product_id"],"columns":["display_name","lifecycle_status","regional_availability","api_status"]},"google_apis":{"primary_key":["provider","api_id"],"columns":["api_name","version","preferred","discovery_rest_url","documentation_url"]},"product_api_relationships":{"primary_key":["provider","product_id","api_id","evidence_url"],"columns":["relationship","verification"]}},"security":{"secrets_stored":False,"tenant_scoping_required":True,"least_privilege_required":True}}
class GoogleCatalogDatabaseRepository:
 PROVIDER="GOOGLE"
 def __init__(self,adapter:Any):
  methods=("upsert_catalog_snapshot","get_catalog_snapshot","list_catalog_snapshots")
  if not all(callable(getattr(adapter,m,None)) for m in methods): raise TypeError("DATABASE_ADAPTER_CONTRACT_MISSING")
  self.adapter=adapter
 def save_snapshot(self,snapshot_id,batch):
  if not isinstance(batch,dict) or batch.get("provider")!="GOOGLE": raise ValueError("GOOGLE_BATCH_REQUIRED")
  if batch.get("ready_for_storage") is not True or batch.get("validation_errors"): raise ValueError("INVALID_BATCH_CANNOT_BE_PERSISTED")
  return self.adapter.upsert_catalog_snapshot("GOOGLE",snapshot_id,GOOGLE_CATALOG_SCHEMA,batch)
 def get_snapshot(self,snapshot_id): return self.adapter.get_catalog_snapshot("GOOGLE",snapshot_id)
 def list_snapshots(self): return self.adapter.list_catalog_snapshots("GOOGLE")
 def schema(self): return GOOGLE_CATALOG_SCHEMA
