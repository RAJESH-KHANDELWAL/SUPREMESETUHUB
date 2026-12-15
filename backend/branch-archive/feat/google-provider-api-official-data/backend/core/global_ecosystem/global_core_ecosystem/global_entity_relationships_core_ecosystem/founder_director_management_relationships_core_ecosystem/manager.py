"""CORE taxonomy data manager: Founder Director Management."""
from __future__ import annotations
from copy import deepcopy
from typing import Any

DATA: dict[str, Any] = {
    "category_key": "founder_director_management_relationships",
    "category_name": "Founder Director Management",
    "ecosystem_type": "CORE",
    "entity_types": [
        "founder",
        "director",
        "officer",
        "manager",
        "company",
        "board"
    ],
    "relationship_types": [
        "founded",
        "directs",
        "manages",
        "appointed_by",
        "owes_fiduciary_duty_to"
    ],
    "required_attributes": [
        "appointment_date",
        "role_title",
        "authority_scope",
        "term",
        "filing_reference"
    ],
    "inverse_relationships": [
        {
            "predicate": "founded",
            "inverse": "inverse_of_founded"
        },
        {
            "predicate": "directs",
            "inverse": "inverse_of_directs"
        },
        {
            "predicate": "manages",
            "inverse": "inverse_of_manages"
        },
        {
            "predicate": "appointed_by",
            "inverse": "inverse_of_appointed_by"
        },
        {
            "predicate": "owes_fiduciary_duty_to",
            "inverse": "inverse_of_owes_fiduciary_duty_to"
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


class ValidationError(ValueError):
    """Raised when a relationship record violates its category contract."""
def _entity_relationship_status(self):
    import re
    label = DATA["category_name"].upper()
    slug = re.sub(r"[^A-Z0-9]+", "-", label).strip("-")
    return {"success": True, "name": f"GLOBAL {label} CORE ECOSYSTEM", "ecosystem_id": f"GLOBAL-{slug}-CORE-ECOSYSTEM", "category_key": DATA["category_key"], "category_name": DATA["category_name"], "live_connection_verified": False, "persistence_enabled": False, "write_api_enabled": False, "catalog_record_counts": {"entity_types": len(DATA["entity_types"]), "relationship_types": len(DATA["relationship_types"]), "required_attributes": len(DATA["required_attributes"])}}
def _entity_relationship_required_fields(self): return list(DATA["required_attributes"])
def _entity_relationship_validate(self, record):
    from copy import deepcopy
    if not isinstance(record, dict): raise ValidationError("Relationship record must be a mapping")
    required = ["relationship_id", "source_entity_id", "target_entity_id", "relationship_type", "verification_status"] + self.get_required_fields()
    missing = [field for field in required if field not in record or record[field] in (None, "")]
    if missing: raise ValidationError("Missing required relationship fields: " + ", ".join(missing))
    if record["source_entity_id"] == record["target_entity_id"]: raise ValidationError("A relationship cannot point an entity to itself")
    state = str(record["verification_status"]).upper()
    if state not in DATA["verification_states"]: raise ValidationError("Unsupported verification status")
    if state == "VERIFIED":
        evidence = record.get("source_urls", [])
        if not isinstance(evidence, list) or not evidence or any(not isinstance(url, str) or not url.startswith(("https://", "http://")) for url in evidence): raise ValidationError("Verified relationships require absolute HTTP(S) source evidence")
    return {"valid": True, "record": deepcopy(record), "live_relationship_verified": False}
EntityRelationshipCategoryCoreManager.status = _entity_relationship_status
EntityRelationshipCategoryCoreManager.get_required_fields = _entity_relationship_required_fields
EntityRelationshipCategoryCoreManager.validate = _entity_relationship_validate

def get_manager() -> EntityRelationshipCategoryCoreManager:
    return EntityRelationshipCategoryCoreManager()

__all__ = ["DATA", "get_manager", "EntityRelationshipCategoryCoreManager"]
