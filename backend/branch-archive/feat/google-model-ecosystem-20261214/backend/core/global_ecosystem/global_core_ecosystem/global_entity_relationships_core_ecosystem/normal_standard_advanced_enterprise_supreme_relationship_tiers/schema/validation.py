"""Relationship validation for normal standard advanced enterprise supreme relationship tiers."""
FIELDS=("relationship_id","subject_id","predicate","object_id")
def validate_relationship(data):
 if not isinstance(data,dict): return ["payload must be an object"]
 errors=[f"{k} is required" for k in FIELDS if not isinstance(data.get(k),str) or not data[k].strip()]
 if data.get("status","UNVERIFIED") not in {"UNVERIFIED","ASSERTED","VERIFIED","REJECTED","REVOKED"}: errors.append("invalid status")
 if data.get("status")=="VERIFIED" and not data.get("source_refs"): errors.append("verified records require source_refs")
 return errors
