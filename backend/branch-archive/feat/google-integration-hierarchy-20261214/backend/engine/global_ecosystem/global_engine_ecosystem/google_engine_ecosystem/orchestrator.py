"""Validated orchestration boundary for the Google ENGINE ecosystem."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any


class EngineOrchestrator:
    """Expose local inspection and an explicitly injected dispatch adapter.

    The orchestrator never creates provider clients, loads credentials, or
    assumes that a product namespace is executable. Dispatch is disabled until
    an adapter is deliberately supplied by the application composition layer.
    """

    def __init__(
        self,
        service: Any,
        dispatcher: Callable[[str, dict[str, Any]], Any] | None = None,
    ) -> None:
        if service is None or not callable(getattr(service, "status", None)):
            raise TypeError("ENGINE_SERVICE_MUST_EXPOSE_STATUS")
        if dispatcher is not None and not callable(dispatcher):
            raise TypeError("ENGINE_DISPATCHER_MUST_BE_CALLABLE")
        self.service = service
        self._dispatcher = dispatcher

    def inspect(self) -> dict[str, Any]:
        snapshot = self.service.status()
        if not isinstance(snapshot, dict):
            raise TypeError("ENGINE_SERVICE_STATUS_MUST_BE_A_DICTIONARY")
        return dict(snapshot)

    def health(self) -> dict[str, Any]:
        snapshot = self.inspect()
        return {
            "layer": "ENGINE",
            "status": "READY" if self.service is not None else "NOT_CONFIGURED",
            "inspection_enabled": True,
            "dispatch_enabled": callable(self._dispatcher),
            "service_status": snapshot,
        }

    def dispatch(
        self,
        operation: str,
        payload: dict[str, Any] | None = None,
    ) -> Any:
        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("VALID_ENGINE_OPERATION_REQUIRED")
        if payload is not None and not isinstance(payload, dict):
            raise TypeError("ENGINE_PAYLOAD_MUST_BE_A_DICTIONARY")
        if not callable(self._dispatcher):
            raise RuntimeError("ENGINE_DISPATCHER_NOT_CONFIGURED")
        return self._dispatcher(operation.strip(), dict(payload or {}))
