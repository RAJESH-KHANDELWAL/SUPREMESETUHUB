"""Metadata-only FastAPI routes for the Global Individual API ecosystem."""
from fastapi import APIRouter, HTTPException
from .manager import get_manager

router = APIRouter(prefix="/global/individual", tags=["global-individual"])
_manager = get_manager()

@router.get("/status")
def individual_status():
    return _manager.status()

@router.get("/modules")
def individual_modules():
    return _manager.list_modules()

@router.get("/modules/{module_id}")
def individual_module(module_id: str):
    item = _manager.get_module(module_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Individual API module not found")
    return item
