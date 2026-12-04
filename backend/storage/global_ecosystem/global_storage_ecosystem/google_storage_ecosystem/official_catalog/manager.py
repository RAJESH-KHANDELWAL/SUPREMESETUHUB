"""Versioned Google catalog snapshot repository with SHA-256 integrity."""
from __future__ import annotations
from datetime import datetime,timezone
from hashlib import sha256
import json
from typing import Any
class GoogleOfficialCatalogRepository:
 PROVIDER="GOOGLE"; NAMESPACE="google_official_catalog"
 def __init__(self,store:Any):
  if not all(callable(getattr(store,m,None)) for m in ("put","get","list_keys")): raise TypeError("STORE_MUST_IMPLEMENT_PUT_GET_LIST_KEYS")
  self.store=store
 def _digest(self,payload): return sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
 def save(self,snapshot_id:str,snapshot:dict[str,Any]):
  if not isinstance(snapshot,dict) or snapshot.get("provider")!=self.PROVIDER: raise ValueError("GOOGLE_SNAPSHOT_REQUIRED")
  if snapshot.get("ready_for_storage") is False or snapshot.get("validation_errors"): raise ValueError("INVALID_BATCH_CANNOT_BE_STORED")
  sources,counts=snapshot.get("sources"),snapshot.get("counts")
  if not isinstance(sources,list) or not sources or not isinstance(counts,dict): raise ValueError("SOURCES_AND_COUNTS_REQUIRED")
  payload=dict(snapshot); digest=self._digest(payload)
  envelope={"snapshot_id":snapshot_id,"provider":self.PROVIDER,"schema_version":snapshot.get("schema_version","1.0.0"),"captured_at":datetime.now(timezone.utc).isoformat(),"source_references":sources,"counts":counts,"payload_sha256":digest,"payload":payload}
  result=self.store.put(self.NAMESPACE,snapshot_id,envelope)
  return {**result,"snapshot_id":snapshot_id,"payload_sha256":digest}
 def get(self,snapshot_id):
  row=self.store.get(self.NAMESPACE,snapshot_id)
  if row is None:return None
  payload=row.get("payload")
  if not isinstance(payload,dict) or self._digest(payload)!=row.get("payload_sha256"): raise ValueError("SNAPSHOT_CHECKSUM_MISMATCH")
  return row
 def list_snapshot_ids(self): return self.store.list_keys(self.NAMESPACE)
