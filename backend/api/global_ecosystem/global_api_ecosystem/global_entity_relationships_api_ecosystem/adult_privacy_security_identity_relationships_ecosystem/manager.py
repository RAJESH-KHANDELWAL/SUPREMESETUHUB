"""API taxonomy data manager: Adult Privacy Security Identity."""
from __future__ import annotations
from copy import deepcopy
from typing import Any

DATA: dict[str, Any] = {
    "category_key": "adult_privacy_security_identity_relationships_ecosystem",
    "category_name": "Adult Privacy Security Identity",
    "ecosystem_type": "API",
    "entity_types": [
        "data_subject",
        "identity_provider",
        "platform",
        "processor",
        "security_vendor"
    ],
    "relationship_types": [
        "verifies_identity_for",
        "processes_personal_data_for",
        "secures_account_for",
        "shares_data_with"
    ],
    "required_attributes": [
        "identity_assurance_level",
        "processing_purpose",
        "lawful_basis",
        "retention_period"
    ],
    "inverse_relationships": [
        {
            "predicate": "verifies_identity_for",
            "inverse": "inverse_of_verifies_identity_for"
        },
        {
            "predicate": "processes_personal_data_for",
            "inverse": "inverse_of_processes_personal_data_for"
        },
        {
            "predicate": "secures_account_for",
            "inverse": "inverse_of_secures_account_for"
        },
        {
            "predicate": "shares_data_with",
            "inverse": "inverse_of_shares_data_with"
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
