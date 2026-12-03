"""Strict, evidence-aware validation for entity relationship metadata."""
from __future__ import annotations
from urllib.parse import urlparse
from .catalog import RELATIONSHIP_TYPES

VERIFICATION_STATES={"UNVERIFIED","PENDING_REVIEW","VERIFIED","REJECTED","EXPIRED"}

class RelationshipPolicyError(ValueError):
    """Raised when a relationship record violates the shared contract."""

class RelationshipPolicy:
    @staticmethod
    def validate(record):
        if not isinstance(record,dict):
            raise RelationshipPolicyError("Relationship record must be an object")
        required=("relationship_id","source_entity_id","target_entity_id","relationship_type")
        missing=[key for key in required if not isinstance(record.get(key),str) or not record[key].strip()]
        if missing:
            raise RelationshipPolicyError("Missing or blank required fields: "+", ".join(missing))
        source=record["source_entity_id"].strip()
        target=record["target_entity_id"].strip()
        if source==target:
            raise RelationshipPolicyError("Self-edge not allowed")
        relation=record["relationship_type"].strip().casefold()
        if relation not in RELATIONSHIP_TYPES:
            raise RelationshipPolicyError("Unsupported relationship type")
        status=record.get("verification_status","UNVERIFIED")
        if not isinstance(status,str) or status.strip().upper() not in VERIFICATION_STATES:
            raise RelationshipPolicyError("Invalid verification status")
        status=status.strip().upper()
        urls=record.get("source_urls",[])
        if not isinstance(urls,list):
            raise RelationshipPolicyError("source_urls must be a list")
        for url in urls:
            if not isinstance(url,str):
                raise RelationshipPolicyError("Evidence URLs must be strings")
            parsed=urlparse(url.strip())
            if parsed.scheme not in {"http","https"} or not parsed.netloc:
                raise RelationshipPolicyError("Evidence URLs must be absolute HTTP(S) URLs")
        if status=="VERIFIED" and not urls:
            raise RelationshipPolicyError("Verified claims require evidence source URLs")
        if not isinstance(record.get("metadata",{}),dict):
            raise RelationshipPolicyError("metadata must be an object")
        return True
