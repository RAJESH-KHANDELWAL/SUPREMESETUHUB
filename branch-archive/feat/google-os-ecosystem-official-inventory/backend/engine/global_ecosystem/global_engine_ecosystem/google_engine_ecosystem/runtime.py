"""Provider-neutral execution runtime used by the Google ENGINE layer."""
from __future__ import annotations

from dataclasses import asdict
from datetime import datetime, timezone
from typing import Any, Callable
from uuid import uuid4


class GoogleEngineRuntime:
    """Dispatch registered operations and persist execution records.

    A storage adapter is injected; the engine does not own durable storage
    implementation or provider HTTP credentials.
    """

    def __init__(self, storage: Any | None = None) -> None:
        self._storage = storage
        self._handlers: dict[str, Callable[[dict[str, Any]], Any]] = {}

    def register(self, operation: str, handler: Callable[[dict[str, Any]], Any]) -> None:
        name = operation.strip()
        if not name or not callable(handler):
            raise ValueError("VALID_OPERATION_AND_HANDLER_REQUIRED")
        if name in self._handlers:
            raise ValueError(f"ENGINE_OPERATION_ALREADY_REGISTERED: {name}")
        self._handlers[name] = handler

    def health(self) -> dict[str, Any]:
        return {"provider": "GOOGLE", "layer": "ENGINE", "status": "READY",
                "registered_operation_count": len(self._handlers),
                "persistent_storage_configured": self._storage is not None}

    def execute(self, operation: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        name = operation.strip()
        handler = self._handlers.get(name)
        if handler is None:
            raise KeyError(f"ENGINE_OPERATION_NOT_REGISTERED: {name}")
        execution_id = str(uuid4())
        record: dict[str, Any] = {
            "execution_id": execution_id, "operation": name, "status": "RUNNING",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        try:
            output = handler(dict(payload or {}))
            record.update(status="SUCCEEDED", output=output)
        except Exception as exc:
            record.update(status="FAILED", error={"type": type(exc).__name__, "message": str(exc)})
        record["finished_at"] = datetime.now(timezone.utc).isoformat()
        if self._storage is not None:
            self._storage.put("google-engine-executions", execution_id, record)
        return record

    def get_execution(self, execution_id: str) -> dict[str, Any] | None:
        if self._storage is None:
            return None
        return self._storage.get("google-engine-executions", execution_id)
