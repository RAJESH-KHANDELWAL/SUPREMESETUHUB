"""Adobe PDF Services-specific service-principal token exchange.

Adobe documents POST https://pdf-services.adobe.io/token with client_id and
client_secret. This is distinct from the generic Adobe IMS OAuth endpoint.
"""
from __future__ import annotations

from threading import Lock
from time import monotonic
from typing import Callable
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import json
import os

PDF_SERVICES_TOKEN_URL = "https://pdf-services.adobe.io/token"


class AdobePdfServicesAuthError(RuntimeError):
    """Safe PDF Services token failure; never includes credentials or body."""


class AdobePdfServicesTokenProvider:
    def __init__(
        self,
        *,
        client_id: str | None = None,
        client_secret: str | None = None,
        timeout: float = 15.0,
        expiry_skew_seconds: int = 60,
        opener: Callable[..., object] = urlopen,
        clock: Callable[[], float] = monotonic,
    ) -> None:
        self.client_id = client_id if client_id is not None else os.getenv("PDF_SERVICES_CLIENT_ID", "")
        self.client_secret = client_secret if client_secret is not None else os.getenv("PDF_SERVICES_CLIENT_SECRET", "")
        if not self.client_id or not self.client_secret:
            raise ValueError("PDF_SERVICES_CLIENT_ID and PDF_SERVICES_CLIENT_SECRET are required")
        if timeout <= 0 or expiry_skew_seconds < 0:
            raise ValueError("Invalid PDF Services token timeout or expiry skew")
        self.timeout = timeout
        self.expiry_skew_seconds = expiry_skew_seconds
        self._opener = opener
        self._clock = clock
        self._lock = Lock()
        self._access_token: str | None = None
        self._expires_at = 0.0

    def get_access_token(self) -> str:
        with self._lock:
            if self._access_token and self._clock() < self._expires_at:
                return self._access_token
            payload = urlencode({
                "client_id": self.client_id,
                "client_secret": self.client_secret,
            }).encode("ascii")
            request = Request(
                PDF_SERVICES_TOKEN_URL,
                data=payload,
                headers={
                    "Accept": "application/json",
                    "Content-Type": "application/x-www-form-urlencoded",
                },
                method="POST",
            )
            try:
                response = self._opener(request, timeout=self.timeout)
                with response as stream:
                    result = json.loads(stream.read().decode("utf-8"))
            except (HTTPError, URLError, TimeoutError, OSError, UnicodeDecodeError, json.JSONDecodeError):
                raise AdobePdfServicesAuthError("Adobe PDF Services token request failed") from None
            token = result.get("access_token") if isinstance(result, dict) else None
            token_type = result.get("token_type", "bearer") if isinstance(result, dict) else ""
            try:
                expires_in = int(result.get("expires_in", 0)) if isinstance(result, dict) else 0
            except (TypeError, ValueError):
                expires_in = 0
            if not isinstance(token, str) or not token or str(token_type).lower() != "bearer" or expires_in <= 0:
                raise AdobePdfServicesAuthError("Adobe PDF Services returned an invalid token response")
            self._access_token = token
            self._expires_at = self._clock() + max(0, expires_in - self.expiry_skew_seconds)
            return token
