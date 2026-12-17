"""Read-only domain taxonomy manager for Travel & Tourism relationships."""
from __future__ import annotations
from copy import deepcopy

DOMAIN = {
    "domain_key": "travel_tourism",
    "domain_name": "Travel & Tourism",
    "ecosystem_type": "API",
    "entity_types": ["traveler", "operator", "accommodation", "destination", "booking"],
    "relationship_types": ["books_with", "operates_at", "guides", "hosts"],
    "write_api_enabled": False,
    "live_external_integration_verified": False,
    "classification": "PROJECT_TAXONOMY_WITH_INTEROPERABILITY_MAPPINGS_PENDING",
}

class DomainRelationshipAPIManager:
    def catalog(self):
        return deepcopy(DOMAIN)
    def status(self):
        return {"success": True, "domain_key": DOMAIN["domain_key"], "domain_name": DOMAIN["domain_name"], "entity_type_count": len(DOMAIN["entity_types"]), "relationship_type_count": len(DOMAIN["relationship_types"]), "write_api_enabled": False, "live_external_integration_verified": False}

def get_manager():
    return DomainRelationshipAPIManager()
