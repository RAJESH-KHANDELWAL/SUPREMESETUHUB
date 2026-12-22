"""Credential-explicit shared REST transport for Google API adapters."""
from __future__ import annotations
import json
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen


class GoogleAPIRequestError(RuntimeError):
    """Sanitized transport error; provider response bodies are never exposed."""


class GoogleRESTAPIService:
    API_ROOT = ""
    SERVICE_NAME = "Google API"
    TIMEOUT_SECONDS = 20
    ALLOWED_METHODS = frozenset({"GET", "POST", "PUT", "PATCH", "DELETE"})

    def status(self) -> dict[str, Any]:
        return {"provider": "Google", "service": self.SERVICE_NAME,
                "api_root": self.API_ROOT, "transport_available": True,
                "credential_required_per_request": True,
                "live_connection_verified": False}

    def build_url(self, path: str, query: dict[str, Any] | None = None) -> str:
        if not self.API_ROOT.startswith("https://"):
            raise ValueError("HTTPS_API_ROOT_REQUIRED")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("API_PATH_REQUIRED")
        relative = path.lstrip("/")
        if relative.startswith(("http:", "https:")) or ".." in relative.split("/"):
            raise ValueError("API_PATH_MUST_BE_RELATIVE")
        root = self.API_ROOT.rstrip("/")
        url = f"{root}/{relative}"
        if query:
            url += "?" + urlencode(query, doseq=True)
        parsed, expected = urlsplit(url), urlsplit(root)
        if parsed.scheme != "https" or parsed.netloc != expected.netloc:
            raise ValueError("GOOGLE_API_HOST_MISMATCH")
        return url

    def request(self, method: str, path: str, *, access_token: str,
                query: dict[str, Any] | None = None,
                body: dict[str, Any] | list[Any] | None = None,
                headers: dict[str, str] | None = None) -> Any:
        verb = str(method).upper()
        if verb not in self.ALLOWED_METHODS:
            raise ValueError("UNSUPPORTED_HTTP_METHOD")
        if not isinstance(access_token, str) or not access_token.strip():
            raise ValueError("GOOGLE_OAUTH_ACCESS_TOKEN_REQUIRED")
        request_headers = {"Authorization": f"Bearer {access_token}",
                           "Accept": "application/json"}
        for name, value in (headers or {}).items():
            if name.casefold() in {"authorization", "host", "content-length"}:
                raise ValueError("RESERVED_HTTP_HEADER")
            request_headers[name] = value
        payload = json.dumps(body).encode("utf-8") if body is not None else None
        if payload is not None:
            request_headers["Content-Type"] = "application/json"
        req = Request(self.build_url(path, query), data=payload,
                      headers=request_headers, method=verb)
        try:
            with urlopen(req, timeout=self.TIMEOUT_SECONDS) as response:
                raw = response.read()
                return json.loads(raw.decode("utf-8")) if raw else None
        except HTTPError as exc:
            raise GoogleAPIRequestError(f"GOOGLE_API_HTTP_ERROR:{exc.code}") from None
        except URLError:
            raise GoogleAPIRequestError("GOOGLE_API_NETWORK_ERROR") from None
        except TimeoutError:
            raise GoogleAPIRequestError("GOOGLE_API_TIMEOUT") from None


__all__ = ["GoogleAPIRequestError", "GoogleRESTAPIService"]
