"""Scope authorization policy for normal standard advanced enterprise supreme relationship tiers API."""
READ_SCOPES={"entity_relationships:read"}
WRITE_SCOPES={"entity_relationships:write"}
ADMIN_SCOPES={"entity_relationships:admin"}
def authorize(scopes,operation):
 required=READ_SCOPES if operation in {"get","list"} else WRITE_SCOPES if operation in {"create","update"} else ADMIN_SCOPES
 return bool(required.intersection(set(scopes or ())))
