"""Read-only domain taxonomy manager for Civil Society & Associations relationships."""
from __future__ import annotations
from copy import deepcopy

DOMAIN = {
    "domain_key": "civil_society",
    "domain_name": "Civil Society & Associations",
    "ecosystem_type": "API",
    "entity_types": ["association", "society", "union", "professional body"],
    "relationship_types": ["member_of", "governed_by", "represents", "collaborates_with"],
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
