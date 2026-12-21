"""Adobe Stock REST client with per-operation auth and host rules."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Callable, Mapping
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, quote, urlencode, urlparse, urlunparse
from urllib.request import HTTPRedirectHandler, Request, build_opener, urlopen


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class AdobeStockApiError(RuntimeError):
    def __init__(self, message: str, *, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


class AdobeStockClient:
    """Contract-driven client. No automatic retries; no implicit licensing actions."""

    def __init__(
        self,
        *,
        api_key: str,
        product: str,
        token_provider: Any = None,
        contract_path: str | Path | None = None,
        timeout: float = 20.0,
        opener: Callable[..., Any] = urlopen,
    ) -> None:
        if not api_key.strip() or not product.strip():
            raise ValueError("Adobe Stock x-api-key and x-Product values are required")
        if timeout <= 0:
            raise ValueError("timeout must be positive")
        self.api_key = api_key
        self.product = product
        self.token_provider = token_provider
        self.contract_path = Path(contract_path) if contract_path else Path(__file__).with_name("api_contract.json")
        self.timeout = timeout
        self._opener = opener
        self._no_redirect_opener = build_opener(_NoRedirect())

    def _contract(self) -> dict[str, Any]:
        try:
            contract = json.loads(self.contract_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise AdobeStockApiError("Adobe Stock API contract could not be loaded") from exc
        if contract.get("provider") != "adobe" or contract.get("family_id") != "stock":
            raise AdobeStockApiError("Adobe Stock API contract identity mismatch")
        if not isinstance(contract.get("endpoint_catalog"), list):
            raise AdobeStockApiError("Adobe Stock endpoint catalog is invalid")
        return contract

    def _token(self) -> str:
        if self.token_provider is None:
            raise ValueError("This Adobe Stock operation requires an IMS bearer-token provider")
        token = self.token_provider.get_access_token()
        if not isinstance(token, str) or not token:
            raise AdobeStockApiError("Adobe Stock bearer-token provider returned no token")
        return token

    @staticmethod
    def _decode_response(status: int, headers: Any, raw: bytes) -> dict[str, Any]:
        text = raw.decode("utf-8", errors="replace")
        try:
            body: Any = json.loads(text) if text else None
        except json.JSONDecodeError:
            body = text
        return {"status_code": status, "headers": dict(headers.items()), "body": body}

    def request_operation(
        self,
        operation: str,
        *,
        path_params: Mapping[str, str] | None = None,
        params: Mapping[str, str] | None = None,
        json_body: Any = None,
        body: bytes | None = None,
        content_type: str | None = None,
        include_optional_bearer: bool = False,
        download_url: str | None = None,
    ) -> dict[str, Any]:
        contract = self._contract()
        matches = [item for item in contract["endpoint_catalog"] if item.get("operation") == operation]
        if len(matches) != 1:
            raise ValueError(f"Expected one Adobe Stock operation named {operation!r}; found {len(matches)}")
        endpoint = matches[0]
        method = str(endpoint.get("method", "")).upper()
        if method not in {"GET", "POST", "DELETE"}:
            raise ValueError("Unsupported Adobe Stock HTTP method")
        if json_body is not None and body is not None:
            raise ValueError("Supply either json_body or raw body, not both")
        if method == "GET" and (json_body is not None or body is not None):
            raise ValueError("Adobe Stock GET operations do not accept a request body")
        if method == "DELETE" and (json_body is not None or body is not None):
            raise ValueError("Adobe Stock DELETE operation does not accept a request body")

        access = contract["access_restrictions"]
        required = set(access["bearer_token_required_for"])
        optional = set(access["bearer_token_optional_for"])
        token = None
        headers = {
            "Accept": "application/json",
            "x-api-key": self.api_key,
            "x-Product": self.product,
        }
        if operation in required or (operation in optional and include_optional_bearer):
            token = self._token()
            if operation == "licensed_asset_download_get":
                pass
            else:
                headers["Authorization"] = f"Bearer {token}"
        elif operation not in optional and operation != "licensed_asset_download_get":
            raise AdobeStockApiError("Operation authentication policy is missing from the contract")

        if operation == "licensed_asset_download_get":
            if not download_url:
                raise ValueError("Use the exact download URL returned by Adobe Content/License")
            parsed = urlparse(download_url)
            if parsed.scheme != "https" or parsed.hostname != "stock.adobe.com" or not parsed.path.startswith("/Rest/Libraries/Download/"):
                raise ValueError("Adobe Stock download URL must be the exact HTTPS stock.adobe.com download URL")
            token = self._token()
            query = [(k, v) for k, v in parse_qsl(parsed.query, keep_blank_values=True) if k != "token"]
            query.append(("token", token))
            url = urlunparse(parsed._replace(query=urlencode(query)))
            headers.pop("x-api-key", None)
            headers.pop("x-Product", None)
        else:
            path = str(endpoint.get("path", ""))
            if not path.startswith("/") or "://" in path or any(part == ".." for part in path.split("/")):
                raise ValueError("Unsafe Adobe Stock contract path")
            supplied = dict(path_params or {})
            placeholders = re.findall(r"\{([A-Za-z][A-Za-z0-9_]*)\}", path)
            if set(placeholders) != set(supplied):
                raise ValueError("Adobe Stock path parameter mismatch")
            for key in placeholders:
                value = supplied[key]
                if not isinstance(value, str) or not value:
                    raise ValueError(f"Path parameter {key!r} must be a non-empty string")
                path = path.replace("{" + key + "}", quote(value, safe=""))
            base = urlparse(str(endpoint.get("base_url", "")))
            if base.scheme != "https" or base.hostname not in {"stock.adobe.io", "stock.adobe.com"}:
                raise ValueError("Unapproved Adobe Stock API host in contract")
            url = str(endpoint["base_url"]).rstrip("/") + path
            if params:
                url += ("&" if "?" in url else "?") + urlencode(params)

        payload = body
        if json_body is not None:
            payload = json.dumps(json_body).encode("utf-8")
            content_type = content_type or "application/json"
        if content_type:
            headers["Content-Type"] = content_type
        request = Request(url, data=payload, headers=headers, method=method)
        opener = self._no_redirect_opener if operation == "licensed_asset_download_get" else self._opener
        try:
            with opener(request, timeout=self.timeout) as response:
                result = self._decode_response(response.status, response.headers, response.read())
        except HTTPError as exc:
            if 300 <= exc.code < 400:
                result = self._decode_response(exc.code, exc.headers, exc.read())
            else:
                raise AdobeStockApiError(f"Adobe Stock API returned HTTP {exc.code}", status_code=exc.code) from None
        except (URLError, TimeoutError, OSError) as exc:
            raise AdobeStockApiError("Adobe Stock API transport failed") from None
        return result


__all__ = ["AdobeStockApiClient", "AdobeStockClient", "AdobeStockApiError"]


AdobeStockApiClient = AdobeStockClient
