"""Validation service for property-business offerings and listings."""
from .catalog import get_catalog
class RealEstateBusinessService:
 def __init__(self): self._catalog=get_catalog()
 def status(self): return {"ecosystem_id":self._catalog["ecosystem_id"],"status":"CATALOG_READY","property_listing_count":0,"live_transactions_enabled":False}
 def list_business_lines(self): return [dict(x) for x in self._catalog["business_lines"]]
 def validate_offering(self, record):
  errors=[]
  for field in ("id","business_line_id","provider_id","jurisdiction","source","verification_status"):
   if not record.get(field): errors.append(f"missing required field: {field}")
  allowed={x["id"] for x in self._catalog["business_lines"]}
  if record.get("business_line_id") and record["business_line_id"] not in allowed: errors.append("unsupported business_line_id")
  if record.get("is_public") and record.get("verification_status")!="verified": errors.append("public offerings require verified status")
  if record.get("rera_applicability")=="applicable" and not record.get("rera_registration_number"): errors.append("RERA registration number required when marked applicable")
  if record.get("price_amount") is not None and (not isinstance(record["price_amount"],(int,float)) or record["price_amount"]<0): errors.append("price_amount must be a non-negative number")
  return errors
