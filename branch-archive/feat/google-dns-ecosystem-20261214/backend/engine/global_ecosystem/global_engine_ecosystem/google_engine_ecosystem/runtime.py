"""Provider-neutral execution runtime used by the Google ENGINE layer.

The runtime owns dispatch and execution lifecycle records. Durable storage is
injected through a small put/get adapter; credentials and provider HTTP clients
belong to the API/integration layer, not this module.
"""
from __future__ import annotations

from datetime import datetime, timezone
from threading import RLock
from typing import Any, Callable
from uuid import uuid4


class GoogleEngineRuntime:
    """Dispatch registered operations and optionally persist execution records.

    Registration and health snapshots are thread-safe. A handler is copied out
    under the lock and invoked after releasing it, so slow provider work never
    blocks unrelated registrations or health checks.
    """

    COLLECTION = "google-engine-executions"

    def __init__(self, storage: Any | None = None) -> None:
        if storage is not None and not (
            callable(getattr(storage, "put", None))
            and callable(getattr(storage, "get", None))
        ):
            raise TypeError("STORAGE_ADAPTER_MUST_EXPOSE_PUT_AND_GET")
        self._storage = storage
        self._handlers: dict[str, Callable[[dict[str, Any]], Any]] = {}
        self._lock = RLock()

    def register(self, operation: str, handler: Callable[[dict[str, Any]], Any]) -> None:
        if not isinstance(operation, str):
            raise TypeError("OPERATION_NAME_MUST_BE_STRING")
        name = operation.strip()
        if not name or not callable(handler):
            raise ValueError("VALID_OPERATION_AND_HANDLER_REQUIRED")
        with self._lock:
            if name in self._handlers:
                raise ValueError(f"ENGINE_OPERATION_ALREADY_REGISTERED: {name}")
            self._handlers[name] = handler

    def health(self) -> dict[str, Any]:
        with self._lock:
            operation_count = len(self._handlers)
        configured = operation_count > 0
        return {
            "provider": "GOOGLE",
            "layer": "ENGINE",
            # Registered local handlers enable dispatch; they do not prove a
            # provider API session or remote connection is ready.
            "status": "HANDLERS_REGISTERED" if configured else "NOT_CONFIGURED",
            "registered_operation_count": operation_count,
            "persistent_storage_configured": self._storage is not None,
            "execution_enabled": configured,
            "handler_dispatch_configured": configured,
            "live_connection_verified": False,
        }

    def execute(self, operation: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("VALID_OPERATION_REQUIRED")
        if payload is not None and not isinstance(payload, dict):
            raise TypeError("ENGINE_PAYLOAD_MUST_BE_A_DICTIONARY")

        name = operation.strip()
        with self._lock:
            handler = self._handlers.get(name)
        if handler is None:
            raise KeyError(f"ENGINE_OPERATION_NOT_REGISTERED: {name}")

        execution_id = str(uuid4())
        record: dict[str, Any] = {
            "execution_id": execution_id,
            "provider": "GOOGLE",
            "layer": "ENGINE",
            "operation": name,
            "status": "RUNNING",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        try:
            output = handler(dict(payload or {}))
            record.update(status="SUCCEEDED", output=output)
        except Exception as exc:
            # Provider/transport exceptions can contain bearer tokens, request
            # details or remote response bodies. Persist only the exception
            # class; never copy raw exception text into execution records.
            record.update(
                status="FAILED",
                error={"type": type(exc).__name__, "message": "HANDLER_EXECUTION_FAILED"},
            )
        record["finished_at"] = datetime.now(timezone.utc).isoformat()

        # Persistence errors are deliberately visible to the caller: returning
        # an apparently durable result when storage failed would be misleading.
        if self._storage is not None:
            # Handler outputs may contain message bodies, file metadata, or
            # credentials returned by an integration. Keep them in the
            # immediate response only; persist execution metadata, not output.
            persisted_record = {
                key: value for key, value in record.items() if key != "output"
            }
            self._storage.put(self.COLLECTION, execution_id, persisted_record)
        return record

    def get_execution(self, execution_id: str) -> dict[str, Any] | None:
        if not isinstance(execution_id, str) or not execution_id.strip():
            raise ValueError("VALID_EXECUTION_ID_REQUIRED")
        if self._storage is None:
            return None
        return self._storage.get(self.COLLECTION, execution_id.strip())
