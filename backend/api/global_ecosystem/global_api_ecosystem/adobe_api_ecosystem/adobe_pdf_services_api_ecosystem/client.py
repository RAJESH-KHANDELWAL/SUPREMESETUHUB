"""Adobe PDF Services REST transport with its required x-api-key header."""
from __future__ import annotations

import os
from typing import Any, Mapping

from ..shared.client import AdobeApiClient


class PdfServicesClient(AdobeApiClient):
    """PDF Services transport; operation-specific workflows remain explicit."""

    def __init__(
        self,
        *,
        base_url: str,
        token_provider,
        client_id: str | None = None,
        timeout: float = 20.0,
    ) -> None:
        self.client_id = client_id if client_id is not None else os.getenv("PDF_SERVICES_CLIENT_ID", "")
        if not self.client_id:
            raise ValueError("PDF_SERVICES_CLIENT_ID is required for the PDF Services x-api-key header")
        super().__init__(base_url=base_url, token_provider=token_provider, timeout=timeout)

    def request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, str] | None = None,
        json_body: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        supplied = dict(headers or {})
        for key, value in supplied.items():
            if key.lower() == "x-api-key" and value != self.client_id:
                raise ValueError("x-api-key must match the configured PDF Services client ID")
        supplied["x-api-key"] = self.client_id
        return super().request(
            method,
            path,
            params=params,
            json_body=json_body,
            headers=supplied,
        )
