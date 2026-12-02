"""Shared, strictly validated, source-aware entity relationship registry."""
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

DATA_PATH=Path(__file__).resolve().parent/"data"/"entity_relationships.json"
ALLOWED_RELATIONSHIPS={"owns","operates","publishes","distributes","parent_of","subsidiary_of","brand_of","founded_by","partner_of","resells","provides_api_to","hosts_content_for","licenses_content_to","age_verifies_for","verifies_consent_for","moderates_for","processes_payments_for","handles_payouts_for","provides_safety_support_to","supplies_technology_to","affiliated_with"}
VERIFICATION_STATES={"UNVERIFIED","PENDING_REVIEW","VERIFIED","REJECTED","EXPIRED"}

def _normalize_record(item:Any,index:int,seen:set[str])->dict[str,Any]:
    if not isinstance(item,dict):
        raise ValueError(f"Relationship record {index} must be an object")
    record=dict(item)
    for field in ("relationship_id","source_entity_id","target_entity_id"):
        value=record.get(field)
        if not isinstance(value,str) or not value.strip():
            raise ValueError(f"Relationship record {index} requires a non-empty {field}")
        record[field]=value.strip()
    rid=record["relationship_id"]
    if rid in seen:
        raise ValueError(f"Duplicate relationship_id: {rid}")
    seen.add(rid)
    if record["source_entity_id"]==record["target_entity_id"]:
        raise ValueError(f"Self relationship is not allowed: {rid}")
    relation=record.get("relationship_type")
    if not isinstance(relation,str) or not relation.strip():
        raise ValueError(f"Relationship {rid} requires relationship_type")
    relation=relation.strip().casefold()
    if relation not in ALLOWED_RELATIONSHIPS:
        raise ValueError(f"Unsupported relationship_type in {rid}")
    record["relationship_type"]=relation
    status=record.get("verification_status","UNVERIFIED")
    if not isinstance(status,str):
        raise ValueError(f"Invalid verification_status in {rid}")
    status=status.strip().upper()
    if status not in VERIFICATION_STATES:
        raise ValueError(f"Invalid verification_status in {rid}")
    record["verification_status"]=status
    urls=record.get("source_urls",[])
    if not isinstance(urls,list):
        raise ValueError(f"source_urls must be a list in {rid}")
    for url in urls:
        if not isinstance(url,str):
            raise ValueError(f"Evidence URLs must be strings in {rid}")
        parsed=urlparse(url.strip())
        if parsed.scheme not in {"http","https"} or not parsed.netloc:
            raise ValueError(f"Evidence URLs must be absolute HTTP(S) URLs in {rid}")
    if status=="VERIFIED" and not urls:
        raise ValueError(f"Verified relationship {rid} requires source_urls")
    metadata=record.get("metadata",{})
    if not isinstance(metadata,dict):
        raise ValueError(f"metadata must be an object in {rid}")
    record["source_urls"]=urls
    record["metadata"]=metadata
    return record

def load_relationships()->list[dict[str,Any]]:
    if not DATA_PATH.exists():
        return []
    try:
        payload=json.loads(DATA_PATH.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as exc:
        raise ValueError("Relationship registry is not readable valid JSON") from exc
    if not isinstance(payload,dict) or not isinstance(payload.get("records",[]),list):
        raise ValueError("Relationship registry must contain a records list")
    seen:set[str]=set()
    return [_normalize_record(item,index,seen) for index,item in enumerate(payload.get("records",[]))]

def search_relationships(entity_id:str|None=None,relationship_type:str|None=None)->list[dict[str,Any]]:
    records=load_relationships()
    entity_filter=entity_id.strip() if isinstance(entity_id,str) else None
    type_filter=relationship_type.strip().casefold() if isinstance(relationship_type,str) else None
    if relationship_type is not None and type_filter not in ALLOWED_RELATIONSHIPS:
        raise ValueError("Unsupported relationship_type filter")
    return [record for record in records if (not entity_filter or entity_filter in {record["source_entity_id"],record["target_entity_id"]}) and (not type_filter or record["relationship_type"]==type_filter)]


def load_category_packages() -> dict[str, Any]:
    """Return manifest-backed API category package inventory (no external calls)."""
    from .category_loader import inspect_category_packages
    return inspect_category_packages()
