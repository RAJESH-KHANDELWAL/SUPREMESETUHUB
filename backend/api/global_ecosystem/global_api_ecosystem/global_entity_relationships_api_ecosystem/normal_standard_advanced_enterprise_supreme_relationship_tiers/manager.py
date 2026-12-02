"""API taxonomy data manager: Relationship Tiers."""
from __future__ import annotations
from copy import deepcopy
from typing import Any

DATA: dict[str, Any] = {
    "category_key": "normal_standard_advanced_enterprise_supreme_relationship_tiers",
    "category_name": "Relationship Tiers",
    "ecosystem_type": "API",
    "entity_types": [
        "individual_record",
        "verified_record",
        "enterprise_record",
        "cross_border_record",
        "governed_record"
    ],
    "relationship_types": [
        "qualifies_for_tier",
        "upgrades_to",
        "downgrades_to",
        "requires_evidence_for",
        "inherits_controls_from"
    ],
    "required_attributes": [
        "tier_code",
        "eligibility_rule",
        "evidence_level",
        "review_interval",
        "service_limit"
    ],
    "inverse_relationships": [
        {
            "predicate": "qualifies_for_tier",
            "inverse": "inverse_of_qualifies_for_tier"
        },
        {
            "predicate": "upgrades_to",
            "inverse": "inverse_of_upgrades_to"
        },
        {
            "predicate": "downgrades_to",
            "inverse": "inverse_of_downgrades_to"
        },
        {
            "predicate": "requires_evidence_for",
            "inverse": "inverse_of_requires_evidence_for"
        },
        {
            "predicate": "inherits_controls_from",
            "inverse": "inverse_of_inherits_controls_from"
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
    "api_operations": [
        "list_category",
        "get_category_catalog",
        "list_entity_types",
        "list_relationship_types",
        "validate_relationship_payload"
    ]
}

class EntityRelationshipCategoryAPIManager:
    """Read-only category catalogue manager."""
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

def get_manager() -> EntityRelationshipCategoryAPIManager:
    return EntityRelationshipCategoryAPIManager()

__all__ = ["DATA", "get_manager", "EntityRelationshipCategoryAPIManager"]
