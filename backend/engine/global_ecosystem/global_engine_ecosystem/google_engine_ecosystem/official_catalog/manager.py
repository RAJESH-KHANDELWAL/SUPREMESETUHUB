"""Validate and prepare deterministic Google catalog ingestion batches."""
from __future__ import annotations
from typing import Any,Iterable
class GoogleOfficialCatalogEngine:
 PROVIDER="GOOGLE"; LAYER="ENGINE"; SCHEMA_VERSION="2.0.0"
 def _rows(self,rows,key,label):
  accepted=[]; errors=[]; seen=set()
  for i,row in enumerate(rows):
   if not isinstance(row,dict): errors.append(f"{label}_INVALID:{i}"); continue
   identity=row.get(key)
   if not isinstance(identity,str) or not identity.strip(): errors.append(f"{label}_IDENTITY_MISSING:{i}"); continue
   if identity in seen: errors.append(f"{label}_DUPLICATE:{identity}"); continue
   if row.get("provider","GOOGLE")!="GOOGLE": errors.append(f"{label}_PROVIDER_MISMATCH:{identity}"); continue
   src=row.get("source_urls") or ([row.get("source_url")] if row.get("source_url") else [])
   if not src or not all(isinstance(x,str) and x.startswith("https://") for x in src): errors.append(f"{label}_SOURCE_MISSING:{identity}"); continue
   seen.add(identity); accepted.append(dict(row))
  return accepted,errors
 def prepare_batch(self,products:Iterable[dict[str,Any]],apis:Iterable[dict[str,Any]],relationships:Iterable[dict[str,Any]]=()):
  ps,pe=self._rows(products,"product_id","PRODUCT"); aps,ae=self._rows(apis,"api_id","API")
  pids={x["product_id"] for x in ps}; aids={x["api_id"] for x in aps}; rels=[]; re=[]
  for i,r in enumerate(relationships):
   if not isinstance(r,dict) or r.get("product_id") not in pids or r.get("api_id") not in aids: re.append(f"RELATIONSHIP_ENDPOINT_INVALID:{i}"); continue
   if not isinstance(r.get("evidence_url"),str) or not r["evidence_url"].startswith("https://"): re.append(f"RELATIONSHIP_EVIDENCE_REQUIRED:{i}"); continue
   rels.append({"product_id":r["product_id"],"api_id":r["api_id"],"relationship":r.get("relationship","EXPOSES_OR_SUPPORTS"),"evidence_url":r["evidence_url"],"verification":"SOURCE_EVIDENCED"})
  errors=pe+ae+re; sources=sorted({u for x in ps+aps for u in (x.get("source_urls") or [x.get("source_url")]) if isinstance(u,str)})
  return {"provider":"GOOGLE","layer":"ENGINE","schema_version":self.SCHEMA_VERSION,"products":ps,"apis":aps,"relationships":rels,"sources":[{"url":u} for u in sources],"counts":{"products":len(ps),"apis":len(aps),"relationships":len(rels)},"validation_errors":errors,"ready_for_storage":not errors,"relationship_inference_enabled":False,"provider_fetch_performed":False}
