"""Shared relationship directory and CORE policy routes."""

from fastapi import APIRouter, Body, HTTPException, Query

from .service import load_relationships, search_relationships
from .integration.core_adapter import (
    CoreIntegrationUnavailable,
    integration_status,
    validate_relationship,
)

router = APIRouter(tags=["GLOBAL ENTITY RELATIONSHIPS API"])


@router.get("/global/entity-relationships/status")
def relationship_status():
    records = load_relationships()
    return {
        "success": True,
        "status": "ready_with_records" if records else "registry_empty",
        "count": len(records),
        "registry_mode": "local_json_read_only",
    }


@router.get("/global/entity-relationships")
def relationship_search(
    entity_id: str | None = Query(default=None),
    relationship_type: str | None = Query(default=None),
):
    try:
        records = search_relationships(entity_id, relationship_type)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return {"success": True, "count": len(records), "items": records}


@router.get("/global/entity-relationships/categories")
def relationship_category_packages():
    from .service import load_category_packages
    return load_category_packages()


@router.get("/global/entity-relationships/integration-status")
def relationship_integration_status():
    try:
        return integration_status()
    except CoreIntegrationUnavailable as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@router.post("/global/entity-relationships/validate")
def relationship_policy_validation(record: dict = Body(...)):
    """Validate against CORE policy only; no relationship is stored or verified."""
    try:
        result = validate_relationship(record)
    except CoreIntegrationUnavailable as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    if not result.get("valid"):
        raise HTTPException(status_code=422, detail=result.get("error", "Invalid relationship"))
    return result


@router.get("/global/entity-relationships/official-sources")
def official_source_search(
    jurisdiction: str | None = Query(default=None),
    authority_type: str | None = Query(default=None),
    domain: str | None = Query(default=None),
):
    """Discover curated issuing authorities; results do not imply live verification."""
    from .official_sources.manager import get_manager
    return get_manager().list_sources(jurisdiction, authority_type, domain)


@router.get("/global/entity-relationships/official-sources/{source_id}")
def official_source_detail(source_id: str):
    from .official_sources.manager import get_manager
    item = get_manager().get_source(source_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Official source not found")
    return {"success": True, "item": item}
