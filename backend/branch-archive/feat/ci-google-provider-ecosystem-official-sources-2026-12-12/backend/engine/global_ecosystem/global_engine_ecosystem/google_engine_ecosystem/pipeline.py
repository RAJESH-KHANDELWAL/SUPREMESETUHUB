"""Google provider execution orchestration inside the ENGINE layer.

CORE policy is injected by the application composition root; ENGINE does not
import sibling layers. API execution and STORAGE persistence are also adapters.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Callable
from uuid import uuid4


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


class GoogleProviderPipeline:
    """Apply injected CORE policy, execute through API, and persist lifecycle metadata."""

    def __init__(
        self,
        *,
        api_executor: Callable[[str, dict[str, Any]], Any],
        storage: Any,
        policy: Any,
        sensitive_authorizer: Callable[[Any, dict[str, Any], str], bool] | None = None,
    ) -> None:
        if not callable(api_executor):
            raise TypeError("GOOGLE_API_EXECUTOR_REQUIRED")
        if not callable(getattr(storage, "save_execution", None)):
            raise TypeError("GOOGLE_EXECUTION_STORAGE_REQUIRED")
        required_policy_methods = (
            "require_tenant_context",
            "validate_capability",
            "classify_capability",
        )
        if any(not callable(getattr(policy, name, None)) for name in required_policy_methods):
            raise TypeError("GOOGLE_CORE_POLICY_ADAPTER_REQUIRED")
        self.api_executor = api_executor
        self.storage = storage
        self.policy = policy
        self.sensitive_authorizer = sensitive_authorizer

    def health(self) -> dict[str, Any]:
        return {
            "provider": "GOOGLE",
            "layer": "ENGINE",
            "status": "READY",
            "api_executor_configured": callable(self.api_executor),
            "storage_writer_configured": callable(getattr(self.storage, "save_execution", None)),
            "core_policy_configured": self.policy is not None,
            "live_google_connection_verified": False,
        }

    def execute(
        self,
        *,
        tenant: Any,
        module: dict[str, Any],
        capability: str,
        operation: str,
        payload: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        self.policy.require_tenant_context(tenant)
        self.policy.validate_capability(module, capability)
        if self.policy.classify_capability(capability) == "SENSITIVE_REQUIRES_EXPLICIT_AUTHORIZATION":
            allowed = callable(self.sensitive_authorizer) and bool(
                self.sensitive_authorizer(tenant, module, capability)
            )
            if not allowed:
                raise PermissionError("EXPLICIT_SENSITIVE_AUTHORIZATION_REQUIRED")
        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("GOOGLE_OPERATION_REQUIRED")
        if payload is not None and not isinstance(payload, dict):
            raise TypeError("GOOGLE_OPERATION_PAYLOAD_MUST_BE_OBJECT")

        execution_id = str(uuid4())
        record = {
            "execution_id": execution_id,
            "tenant_id": tenant.tenant_id,
            "actor_id": tenant.actor_id,
            "module_id": str(module.get("module_id") or module.get("id") or "GOOGLE"),
            "capability": capability,
            "operation": operation,
            "status": "RUNNING",
            "started_at": _now(),
            "finished_at": None,
            "error_code": None,
        }
        self.storage.save_execution(record)
        try:
            output = self.api_executor(operation, dict(payload or {}))
        except Exception as exc:
            record.update(status="FAILED", finished_at=_now(), error_code=type(exc).__name__)
            self.storage.save_execution(record)
            return {
                "success": False,
                "execution_id": execution_id,
                "status": "FAILED",
                "error": "GOOGLE_API_OPERATION_FAILED",
                "error_type": type(exc).__name__,
            }

        record.update(status="SUCCEEDED", finished_at=_now())
        self.storage.save_execution(record)
        return {"success": True, "execution_id": execution_id, "status": "SUCCEEDED", "output": output}


__all__ = ["GoogleProviderPipeline"]
