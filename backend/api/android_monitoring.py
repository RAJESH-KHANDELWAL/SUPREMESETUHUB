"""Authenticated REST API for Android workflow monitoring."""
from __future__ import annotations
import httpx
from fastapi import APIRouter, Depends, HTTPException, Query
from backend.monitoring.global_ecosystem.global_monitoring_ecosystem.global_android_monitoring_ecosystem.manager import get_tracker
from backend.security.dependencies import require_admin

router = APIRouter(prefix="/api/v1/monitoring/android", tags=["Android Workflow Monitoring"], dependencies=[Depends(require_admin)])

@router.get("/status")
def android_monitoring_status():
    return get_tracker().status()

@router.post("/sync")
def sync_android_workflow_runs(limit: int = Query(default=25, ge=1, le=100)):
    try:
        return get_tracker().sync(per_page=limit)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except httpx.HTTPStatusError as exc:
        raise HTTPException(status_code=502, detail=f"GITHUB_ACTIONS_SYNC_FAILED_HTTP_{exc.response.status_code}") from exc
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=503, detail="GITHUB_API_UNAVAILABLE") from exc

@router.get("/runs")
def list_android_workflow_runs(limit: int = Query(default=25, ge=1, le=100)):
    return get_tracker().list_runs(limit=limit)

@router.get("/runs/{run_id}")
def get_android_workflow_run(run_id: int):
    result = get_tracker().get_run(run_id)
    if result is None:
        raise HTTPException(status_code=404, detail="ANDROID_WORKFLOW_RUN_NOT_TRACKED")
    return {"success": True, "run": result}
