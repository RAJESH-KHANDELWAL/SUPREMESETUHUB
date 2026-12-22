"""Composition root connecting Google CORE, API, ENGINE and STORAGE layers."""
from __future__ import annotations

from typing import Any

from .contracts import CoreResult, TenantContext


class GoogleEcosystemRuntime:
    """Tenant-validated facade over the four Google ecosystem layers.

    Dependencies are injected to keep layer boundaries explicit and make the
    composition testable without Google credentials or network access.
    """

    def __init__(self, core_manager: Any, api_client: Any,
                 engine: Any, storage: Any) -> None:
        self.core_manager = core_manager
        self.api_client = api_client
        self.engine = engine
        self.storage = storage
        self.engine.register("google.api.request", self._perform_api_request)

    def _perform_api_request(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.api_client.request(
            payload["method"], payload["url"],
            params=payload.get("params"), body=payload.get("body"),
        )

    def health(self) -> dict[str, Any]:
        return {
            "provider": "GOOGLE",
            "layers": {
                "CORE": {"status": "READY", "manager_available": self.core_manager is not None},
                "API": {"status": "CONFIGURED", "client_available": self.api_client is not None},
                "ENGINE": self.engine.health(),
                "STORAGE": {"status": "CONFIGURED", "adapter": type(self.storage).__name__},
            },
        }

    def execute_api_request(self, tenant: TenantContext, product_id: str, *,
                            method: str, url: str,
                            params: dict[str, str] | None = None,
                            body: dict[str, Any] | list[Any] | None = None) -> CoreResult:
        tenant.validate()
        product = self.core_manager.get_product(product_id)
        if product is None:
            return CoreResult(False, "GOOGLE-CORE-ECOSYSTEM", "REJECTED",
                              errors=["GOOGLE_PRODUCT_NOT_REGISTERED"],
                              request_id=tenant.request_id)
        execution = self.engine.execute("google.api.request", {
            "method": method, "url": url, "params": params, "body": body,
            "tenant_id": tenant.tenant_id, "actor_id": tenant.actor_id,
            "product_id": product_id,
        })
        if execution["status"] != "SUCCEEDED":
            error = execution.get("error") or {}
            return CoreResult(False, "GOOGLE-CORE-ECOSYSTEM", "ERROR",
                              data={"execution_id": execution["execution_id"]},
                              errors=[error.get("message", "GOOGLE_EXECUTION_FAILED")],
                              request_id=tenant.request_id)
        return CoreResult(True, "GOOGLE-CORE-ECOSYSTEM", "SUCCEEDED",
                          data={"product": product, "execution": execution},
                          request_id=tenant.request_id)


__all__ = ["GoogleEcosystemRuntime"]
