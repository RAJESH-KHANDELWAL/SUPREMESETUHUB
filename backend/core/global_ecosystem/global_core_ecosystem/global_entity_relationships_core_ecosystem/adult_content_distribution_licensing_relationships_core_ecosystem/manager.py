"""CORE taxonomy data manager: Adult Content Distribution Licensing."""
from __future__ import annotations
from copy import deepcopy
from typing import Any

DATA: dict[str, Any] = {
    "category_key": "adult_content_distribution_licensing_relationships",
    "category_name": "Adult Content Distribution Licensing",
    "ecosystem_type": "CORE",
    "entity_types": [
        "rights_holder",
        "producer",
        "licensee",
        "distributor",
        "platform"
    ],
    "relationship_types": [
        "licenses_content_to",
        "distributes_content_for",
        "sublicenses_to",
        "collects_royalties_for"
    ],
    "required_attributes": [
        "license_id",
        "rights_scope",
        "territory",
        "term_start",
        "term_end"
    ],
    "inverse_relationships": [
        {
            "predicate": "licenses_content_to",
            "inverse": "inverse_of_licenses_content_to"
        },
        {
            "predicate": "distributes_content_for",
            "inverse": "inverse_of_distributes_content_for"
        },
        {
            "predicate": "sublicenses_to",
            "inverse": "inverse_of_sublicenses_to"
        },
        {
            "predicate": "collects_royalties_for",
            "inverse": "inverse_of_collects_royalties_for"
        }
    ],
    "lifecycle_states": [
        "PROPOSED",
        "ACTIVE",
        "SUSPENDED",
        "EXPIRED",
        "REVOKED",
        "ARCHIVED"
    ],
    "verification_states": [
        "UNVERIFIED",
        "PENDING_REVIEW",
        "VERIFIED",
        "REJECTED",
        "EXPIRED"
    ],
    "governance_controls": [
        "source_provenance_required",
        "jurisdiction_scoped",
        "effective_dates_supported",
        "privacy_minimization",
        "role_based_access",
        "audit_trail"
    ],
    "source_basis": [
        {
            "id": "SCHEMA_ORG",
            "name": "Schema.org",
            "url": "https://schema.org/docs/schemas.html",
            "status": "OFFICIAL_VOCABULARY"
        },
        {
            "id": "W3C_PROV_O",
            "name": "W3C PROV-O",
            "url": "https://www.w3.org/TR/prov-o/",
            "status": "W3C_RECOMMENDATION"
        },
        {
            "id": "W3C_ORG",
            "name": "W3C Organization Ontology",
            "url": "https://www.w3.org/TR/vocab-org/",
            "status": "W3C_RECOMMENDATION"
        }
    ],
    "classification": "MIXED_OFFICIAL_STANDARDS_AND_PROJECT_TAXONOMY",
    "data_scope": "taxonomy_definitions_not_real_world_identity_claims",
    "safety_boundary": "Adult-industry categories apply only to consenting adults; exclude minors, coercion, trafficking, non-consensual imagery and sexual violence.",
    "api_operations": []
}

class EntityRelationshipCategoryCoreManager:
    """Canonical in-process taxonomy data manager."""
    def catalog(self) -> dict[str, Any]:
        return deepcopy(DATA)
    def entity_types(self) -> list[str]:
        return list(DATA["entity_types"])
    def relationship_types(self) -> list[str]:
        return list(DATA["relationship_types"])
    def status(self) -> dict[str, Any]:
        return {
            "success": True,
            "category_key": DATA["category_key"],
            "category_name": DATA["category_name"],
            "catalog_record_counts": {
                "entity_types": len(DATA["entity_types"]),
                "relationship_types": len(DATA["relationship_types"]),
                "required_attributes": len(DATA["required_attributes"]),
            },
            "write_api_enabled": False,
            "live_external_integration_verified": False,
            "classification": DATA["classification"],
        }

def get_manager() -> EntityRelationshipCategoryCoreManager:
    return EntityRelationshipCategoryCoreManager()

__all__ = ["DATA", "get_manager", "EntityRelationshipCategoryCoreManager"]
