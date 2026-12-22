"""Adobe OAuth Server-to-Server token provider.

Secrets remain server-side. The provider caches tokens until shortly before expiry;
Adobe client_credentials grants do not use refresh tokens.
"""
from __future__ import annotations

from dataclasses import dataclass
from threading import Lock
from time import monotonic
from typing import Callable, Protocol
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import json
import os


ADOBE_IMS_TOKEN_URL = "https://ims-na1.adobelogin.com/ims/token/v3"


class AccessTokenProvider(Protocol):
    def get_access_token(self) -> str:
        """Return a short-lived access token from a secure token store."""


@dataclass(frozen=True)
class AdobeOAuthReadiness:
    client_id_present: bool
    client_secret_present: bool
    scopes_present: bool = False

    @property
    def configured(self) -> bool:
        return self.client_id_present and self.client_secret_present and self.scopes_present


def oauth_readiness(environ: dict[str, str] | None = None) -> AdobeOAuthReadiness:
    """Report required configuration presence only; never validates live access."""
    values = os.environ if environ is None else environ
    return AdobeOAuthReadiness(
        client_id_present=bool(values.get("ADOBE_CLIENT_ID")),
        client_secret_present=bool(values.get("ADOBE_CLIENT_SECRET")),
        scopes_present=bool(values.get("ADOBE_SCOPES")),
    )


class AdobeOAuthError(RuntimeError):
    """Safe OAuth failure that never includes credentials or response bodies."""


class AdobeOAuthServerToServerTokenProvider:
    """Fetch and cache Adobe IMS OAuth Server-to-Server access tokens.

    Required environment variables: ADOBE_CLIENT_ID, ADOBE_CLIENT_SECRET,
    ADOBE_SCOPES. Scopes must be copied from the configured Developer Console
    credential; this class deliberately does not guess product scopes.
    """

    def __init__(
        self,
        *,
        client_id: str | None = None,
        client_secret: str | None = None,
        scopes: str | None = None,
        timeout: float = 15.0,
        expiry_skew_seconds: int = 60,
        opener: Callable[..., object] = urlopen,
        clock: Callable[[], float] = monotonic,
    ) -> None:
        self.client_id = client_id if client_id is not None else os.getenv("ADOBE_CLIENT_ID", "")
        self.client_secret = client_secret if client_secret is not None else os.getenv("ADOBE_CLIENT_SECRET", "")
        raw_scopes = scopes if scopes is not None else os.getenv("ADOBE_SCOPES", "")
        self.scopes = ",".join(part.strip() for part in raw_scopes.split(",") if part.strip())
        if not self.client_id or not self.client_secret or not self.scopes:
            raise ValueError("ADOBE_CLIENT_ID, ADOBE_CLIENT_SECRET and ADOBE_SCOPES are required")
        if timeout <= 0 or expiry_skew_seconds < 0:
            raise ValueError("Invalid OAuth timeout or expiry skew")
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
                "grant_type": "client_credentials",
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "scope": self.scopes,
            }).encode("ascii")
            request = Request(
                ADOBE_IMS_TOKEN_URL,
                data=payload,
                headers={"Accept": "application/json", "Content-Type": "application/x-www-form-urlencoded"},
                method="POST",
            )
            try:
                response = self._opener(request, timeout=self.timeout)
                with response as stream:
                    result = json.loads(stream.read().decode("utf-8"))
            except (HTTPError, URLError, TimeoutError, OSError, UnicodeDecodeError, json.JSONDecodeError):
                raise AdobeOAuthError("Adobe IMS token request failed") from None
            token = result.get("access_token") if isinstance(result, dict) else None
            token_type = result.get("token_type", "bearer") if isinstance(result, dict) else ""
            try:
                expires_in = int(result.get("expires_in", 0)) if isinstance(result, dict) else 0
            except (TypeError, ValueError):
                expires_in = 0
            if not isinstance(token, str) or not token or str(token_type).lower() != "bearer" or expires_in <= 0:
                raise AdobeOAuthError("Adobe IMS returned an invalid token response")
            self._access_token = token
            self._expires_at = self._clock() + max(0, expires_in - self.expiry_skew_seconds)
            return token
