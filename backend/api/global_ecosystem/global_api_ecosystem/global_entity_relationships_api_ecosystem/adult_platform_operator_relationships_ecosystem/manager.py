"""API taxonomy data manager: Adult Platform Operator."""
from __future__ import annotations
from copy import deepcopy
from typing import Any

DATA: dict[str, Any] = {
    "category_key": "adult_platform_operator_relationships_ecosystem",
    "category_name": "Adult Platform Operator",
    "ecosystem_type": "API",
    "entity_types": [
        "platform",
        "operator_company",
        "publisher",
        "creator",
        "moderator",
        "regulator"
    ],
    "relationship_types": [
        "operated_by",
        "hosts_account_for",
        "moderates_content_for",
        "reports_to"
    ],
    "required_attributes": [
        "platform_id",
        "operator_id",
        "terms_version",
        "moderation_standard"
    ],
    "inverse_relationships": [
        {
            "predicate": "operated_by",
            "inverse": "inverse_of_operated_by"
        },
        {
            "predicate": "hosts_account_for",
            "inverse": "inverse_of_hosts_account_for"
        },
        {
            "predicate": "moderates_content_for",
            "inverse": "inverse_of_moderates_content_for"
        },
        {
            "predicate": "reports_to",
            "inverse": "inverse_of_reports_to"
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
