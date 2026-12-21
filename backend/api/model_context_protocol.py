"""Stateless Streamable HTTP MCP endpoint for SUPREMESETUHUB tracker tools."""
from __future__ import annotations
import hmac
import json
import os
from typing import Any
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse, Response
from backend.monitoring.global_ecosystem.global_monitoring_ecosystem.global_android_monitoring_ecosystem.manager import get_tracker

router = APIRouter(tags=["Model Context Protocol"])

TOOLS = [
    {"name": "get_android_workflow_status", "description": "Read Android workflow tracker status and failure totals.", "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}, "annotations": {"readOnlyHint": True, "destructiveHint": False}},
    {"name": "sync_android_workflow_runs", "description": "Fetch recent Android workflow runs and failed-job summaries from GitHub and persist them in the backend tracker.", "inputSchema": {"type": "object", "properties": {"limit": {"type": "integer", "minimum": 1, "maximum": 100, "default": 25}}, "additionalProperties": False}, "annotations": {"readOnlyHint": False, "destructiveHint": False}},
    {"name": "list_android_workflow_runs", "description": "List Android workflow runs stored in the backend tracker.", "inputSchema": {"type": "object", "properties": {"limit": {"type": "integer", "minimum": 1, "maximum": 100, "default": 25}}, "additionalProperties": False}, "annotations": {"readOnlyHint": True, "destructiveHint": False}},
    {"name": "get_android_workflow_run", "description": "Read one tracked Android workflow run by GitHub Actions run ID.", "inputSchema": {"type": "object", "properties": {"run_id": {"type": "integer", "minimum": 1}}, "required": ["run_id"], "additionalProperties": False}, "annotations": {"readOnlyHint": True, "destructiveHint": False}},
]

def _reply(request_id: Any, result: dict[str, Any]):
    return JSONResponse({"jsonrpc": "2.0", "id": request_id, "result": result})

def _tool_result(value: Any, is_error: bool = False):
    return {"content": [{"type": "text", "text": json.dumps(value, ensure_ascii=False, default=str)}], "isError": is_error}

@router.post("/mcp")
async def mcp_endpoint(request: Request):
    expected = os.getenv("SUPREME_MCP_API_KEY", "").strip()
    authorization = request.headers.get("authorization", "")
    supplied = authorization[7:].strip() if authorization.lower().startswith("bearer ") else ""
    if not expected or not supplied or not hmac.compare_digest(expected, supplied):
        return JSONResponse({"error": "MCP_AUTHENTICATION_REQUIRED"}, status_code=401, headers={"WWW-Authenticate": "Bearer"})
    try:
        message = await request.json()
    except Exception:
        return JSONResponse({"error": "INVALID_JSON"}, status_code=400)
    if not isinstance(message, dict) or message.get("jsonrpc") != "2.0":
        return JSONResponse({"error": "INVALID_JSON_RPC_REQUEST"}, status_code=400)
    method = message.get("method")
    request_id = message.get("id")
    if method == "notifications/initialized":
        return Response(status_code=202)
    if method == "ping":
        return _reply(request_id, {})
    if method == "initialize":
        requested = (message.get("params") or {}).get("protocolVersion", "2025-03-26")
        supported = {"2025-03-26", "2025-06-18", "2024-11-05"}
        version = requested if requested in supported else "2025-03-26"
        return _reply(request_id, {
            "protocolVersion": version,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "SUPREMESETUHUB Android Workflow Tracker", "version": "1.0.0"},
            "instructions": "Inspect and synchronize Android GitHub Actions workflow runs stored by the SUPREMESETUHUB backend.",
        })
    if method == "tools/list":
        return _reply(request_id, {"tools": TOOLS})
    if method == "tools/call":
        params = message.get("params") or {}
        name = params.get("name")
        arguments = params.get("arguments") or {}
        tracker = get_tracker()
        try:
            if name == "get_android_workflow_status":
                value = tracker.status()
            elif name == "sync_android_workflow_runs":
                value = tracker.sync(per_page=arguments.get("limit", 25))
            elif name == "list_android_workflow_runs":
                value = tracker.list_runs(limit=arguments.get("limit", 25))
            elif name == "get_android_workflow_run":
                run_id = arguments.get("run_id")
                if not isinstance(run_id, int) or run_id < 1:
                    raise ValueError("run_id must be a positive integer")
                value = tracker.get_run(run_id)
                if value is None:
                    raise LookupError("ANDROID_WORKFLOW_RUN_NOT_TRACKED")
            else:
                return _reply(request_id, _tool_result({"error": "UNKNOWN_TOOL", "tool": name}, True))
            return _reply(request_id, _tool_result(value))
        except Exception as exc:
            return _reply(request_id, _tool_result({"error": type(exc).__name__, "message": str(exc)}, True))
    return JSONResponse({"jsonrpc": "2.0", "id": request_id, "error": {"code": -32601, "message": "Method not found"}})

