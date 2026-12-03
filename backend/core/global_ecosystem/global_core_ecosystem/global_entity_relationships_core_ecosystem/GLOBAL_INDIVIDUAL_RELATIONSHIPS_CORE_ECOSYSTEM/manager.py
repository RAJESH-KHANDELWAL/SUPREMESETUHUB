"""Read-only manager for Individual Relationships CORE Ecosystem."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from .ecosystem_config import ECOSYSTEM_ID, CATEGORY_KEY

ROOT = Path(__file__).resolve().parent
DATA = {
    "category_key": CATEGORY_KEY,
    "category_name": "Individual Relationships",
    "domain_areas": ["individual_identity","individual_profiles","individual_attributes","individual_identifiers","individual_roles","individual_status","individual_capacities","individual_relationships","individual_associations","individual_affiliations","individual_memberships","individual_connections","individual_authority","individual_responsibilities","individual_rights","individual_obligations","individual_interactions","individual_lifecycle","individual_relationship_types","individual_relationship_categories"],
    "required_attributes": ["valid_from", "valid_to", "evidence_ref"],
    "verification_states": ["UNVERIFIED", "PENDING_REVIEW", "VERIFIED", "REJECTED", "EXPIRED"],
    "classification": "PROJECT_TAXONOMY_WITH_SOURCE_LINKED_REFERENCES",
    "data_scope": "taxonomy_definitions_not_real_world_identity_claims",
}

class ValidationError(ValueError):
    """Raised when a relationship record violates this domain contract."""

class IndividualRelationshipsCoreManager:
    def catalog(self) -> dict[str, Any]:
        return json.loads(json.dumps(DATA))

    def status(self) -> dict[str, Any]:
        return {
            "success": True,
            "name": "GLOBAL INDIVIDUAL RELATIONSHIPS CORE ECOSYSTEM",
            "ecosystem_id": ECOSYSTEM_ID,
            "category_key": CATEGORY_KEY,
            "category_name": DATA["category_name"],
            "domain_area_count": len(DATA["domain_areas"]),
            "live_connection_verified": False,
            "persistence_enabled": False,
            "write_api_enabled": False,
        }

    def get_required_fields(self) -> list[str]:
        return list(DATA["required_attributes"])

    def validate(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise ValidationError("Relationship record must be a mapping")
        required = ["relationship_id", "source_entity_id", "target_entity_id", "relationship_type", "verification_status"] + self.get_required_fields()
        missing = [field for field in required if field not in record or record[field] in (None, "")]
        if missing:
            raise ValidationError("Missing required relationship fields: " + ", ".join(missing))
        if record["source_entity_id"] == record["target_entity_id"]:
            raise ValidationError("A relationship cannot point an entity to itself")
        state = str(record["verification_status"]).upper()
        if state not in DATA["verification_states"]:
            raise ValidationError("Unsupported verification status")
        if state == "VERIFIED":
            evidence = record.get("source_urls", [])
            if not isinstance(evidence, list) or not evidence or any(not isinstance(url, str) or not url.startswith(("https://", "http://")) for url in evidence):
                raise ValidationError("Verified relationships require absolute HTTP(S) source evidence")
        return {"valid": True, "record": json.loads(json.dumps(record)), "live_relationship_verified": False}

def get_manager() -> IndividualRelationshipsCoreManager:
    return IndividualRelationshipsCoreManager()

__all__ = ["DATA", "ValidationError", "IndividualRelationshipsCoreManager", "get_manager"]
