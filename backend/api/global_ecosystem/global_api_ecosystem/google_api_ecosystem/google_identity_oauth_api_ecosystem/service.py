"""Google Identity and OAuth 2.0 API transport adapter."""
from __future__ import annotations

import socket
from typing import Any
from urllib.parse import urlencode

from ..transport import (
    MAX_REQUEST_BODY_BYTES,
    GoogleAPIRequestError,
    GoogleRESTAPIService,
)


class GoogleIdentityOAuthAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Identity and OAuth 2.0"
    API_ROOT = "https://oauth2.googleapis.com"

    def exchange_authorization_code(
        self,
        *,
        code: str,
        client_id: str,
        redirect_uri: str,
        client_secret: str | None = None,
    ) -> dict[str, Any]:
        """Exchange an authorization code using Google's form-encoded token contract.

        The OAuth token endpoint does not use the shared resource-API Bearer
        request contract. In particular, credentials are sent as a URL-encoded
        POST body and must never be added to logs or exception messages.
        """
        fields = {
            "code": code,
            "client_id": client_id,
            "redirect_uri": redirect_uri,
            "grant_type": "authorization_code",
        }
        if client_secret is not None:
            fields["client_secret"] = client_secret

        for name, value in fields.items():
            if (
                not isinstance(value, str)
                or not value.strip()
                or any(ord(char) < 32 or ord(char) == 127 for char in value)
            ):
                raise ValueError(f"GOOGLE_OAUTH_{name.upper()}_REQUIRED_OR_INVALID")

        payload = urlencode(fields).encode("utf-8")
        if len(payload) > MAX_REQUEST_BODY_BYTES:
            raise ValueError("GOOGLE_OAUTH_TOKEN_REQUEST_TOO_LARGE")

        headers = {
            "Accept": "application/json",
            "Content-Type": "application/x-www-form-urlencoded",
        }
        try:
            result = self._transport(
                "POST",
                self.build_url("token"),
                headers,
                payload,
                self._timeout_seconds,
            )
        except GoogleAPIRequestError:
            raise
        except (TimeoutError, socket.timeout):
            raise GoogleAPIRequestError("GOOGLE_OAUTH_TOKEN_ENDPOINT_TIMEOUT") from None
        except Exception:
            raise GoogleAPIRequestError("GOOGLE_OAUTH_TOKEN_ENDPOINT_TRANSPORT_ERROR") from None

        if not isinstance(result, dict):
            raise GoogleAPIRequestError("GOOGLE_OAUTH_INVALID_TRANSPORT_RESPONSE")
        try:
            status = int(result.get("status_code", 0))
        except (TypeError, ValueError):
            status = 0
        if status < 200 or status >= 300:
            raise GoogleAPIRequestError(f"GOOGLE_OAUTH_TOKEN_ENDPOINT_HTTP_ERROR:{status}", status)

        token_payload = result.get("body")
        if not isinstance(token_payload, dict) or not isinstance(
            token_payload.get("access_token"), str
        ) or not token_payload["access_token"]:
            raise GoogleAPIRequestError("GOOGLE_OAUTH_INVALID_TOKEN_RESPONSE")
        return {
            "status_code": status,
            "headers": dict(result.get("headers") or {}),
            "body": token_payload,
        }


APIService = GoogleIdentityOAuthAPIService
__all__ = ["GoogleIdentityOAuthAPIService", "APIService"]
