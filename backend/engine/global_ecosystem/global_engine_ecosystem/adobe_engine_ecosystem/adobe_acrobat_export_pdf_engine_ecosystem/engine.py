"""Handler-injected execution boundary; no undocumented Adobe API is assumed."""
from __future__ import annotations
from typing import Any, Callable

class AdobeAcrobatExportPdfEngine:
    provider = "ADOBE"
    ecosystem_id = "adobe_acrobat_export_pdf"

    def __init__(self, handler: Callable[[str, dict[str, Any]], Any] | None = None) -> None:
        self._handler = handler

    def status(self) -> dict[str, Any]:
        return {"layer": "ENGINE", "provider": self.provider, "ecosystem_id": self.ecosystem_id,
                "status": "READY" if callable(self._handler) else "NOT_CONFIGURED",
                "live_connection_verified": False}

    def execute(self, operation: str, payload: dict[str, Any] | None = None) -> Any:
        if not callable(self._handler):
            raise NotImplementedError("ADOBE_ACROBAT_EXPORT_PDF_HANDLER_NOT_CONFIGURED")
        operation = str(operation).strip()
        if not operation:
            raise ValueError("ENGINE_OPERATION_REQUIRED")
        return self._handler(operation, dict(payload or {}))

def create_engine(handler=None) -> AdobeAcrobatExportPdfEngine:
    return AdobeAcrobatExportPdfEngine(handler)
