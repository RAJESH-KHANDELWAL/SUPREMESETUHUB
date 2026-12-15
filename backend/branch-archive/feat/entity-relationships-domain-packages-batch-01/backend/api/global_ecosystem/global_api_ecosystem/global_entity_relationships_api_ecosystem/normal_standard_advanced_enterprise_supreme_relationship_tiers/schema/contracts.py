"""API request validation for normal standard advanced enterprise supreme relationship tiers."""
REQUIRED=("relationship_id","subject_id","predicate","object_id")
def validate_create_request(payload):
 if not isinstance(payload,dict): return ["body must be an object"]
 return [f"{k} is required" for k in REQUIRED if not isinstance(payload.get(k),str) or not payload[k].strip()]
