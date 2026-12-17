"""Google Maps Platform product-specific REST API adapter."""
from __future__ import annotations

import json
from typing import Any

from ..transport import (
    MAX_REQUEST_BODY_BYTES,
    GoogleAPIRequestError,
    GoogleRESTAPIService,
)


class GoogleMapsPlatformAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Maps Platform"
    # This root represents legacy Maps Web Service endpoints. Newer Maps
    # products can use different service hosts and product-specific contracts.
    API_ROOT = "https://maps.googleapis.com/maps/api"

    def request_response_with_api_key(
        self,
        method: str,
        path: str,
        *,
        api_key: str,
        query: dict[str, Any] | None = None,
        body: dict[str, Any] | list[Any] | None = None,
    ) -> dict[str, Any]:
        """Call a Maps Web Service endpoint using its API-key query contract.

        Keep API keys out of source control and logs. Restrict keys in Google
        Cloud to the required APIs and application origins/IP addresses.
        This method does not imply that every Maps product uses API keys.
        """
        if (
            not isinstance(api_key, str)
            or not api_key.strip()
            or api_key != api_key.strip()
            or any(ord(char) < 33 or ord(char) == 127 for char in api_key)
        ):
            raise ValueError("GOOGLE_MAPS_API_KEY_REQUIRED_OR_INVALID")
        if query is not None and not isinstance(query, dict):
            raise ValueError("GOOGLE_API_QUERY_PARAMETERS_MUST_BE_AN_OBJECT")
        parameters = dict(query or {})
        if any(not isinstance(key, str) for key in parameters):
            raise ValueError("GOOGLE_API_QUERY_PARAMETERS_MUST_BE_AN_OBJECT")
        if "key" in parameters:
            raise ValueError("GOOGLE_MAPS_API_KEY_MUST_USE_DEDICATED_ARGUMENT")

        verb = str(method).upper().strip()
        if verb not in self.ALLOWED_METHODS:
            raise ValueError("UNSUPPORTED_HTTP_METHOD")

        payload = None
        headers = {"Accept": "application/json"}
        if body is not None:
            try:
                payload = json.dumps(body, separators=(",", ":")).encode("utf-8")
            except (TypeError, ValueError):
                raise ValueError("GOOGLE_API_REQUEST_BODY_MUST_BE_JSON_SERIALIZABLE") from None
            if len(payload) > MAX_REQUEST_BODY_BYTES:
                raise ValueError("GOOGLE_API_REQUEST_BODY_TOO_LARGE")
            headers["Content-Type"] = "application/json"

        parameters["key"] = api_key
        try:
            result = self._transport(
                verb,
                self.build_url(path, parameters),
                headers,
                payload,
                self._timeout_seconds,
            )
        except GoogleAPIRequestError:
            raise
        except Exception:
            raise GoogleAPIRequestError("GOOGLE_MAPS_API_TRANSPORT_ERROR") from None

        if not isinstance(result, dict):
            raise GoogleAPIRequestError("GOOGLE_API_INVALID_TRANSPORT_RESPONSE")
        try:
            status = int(result.get("status_code", 0))
        except (TypeError, ValueError):
            status = 0
        if status < 200 or status >= 300:
            raise GoogleAPIRequestError(f"GOOGLE_MAPS_API_HTTP_ERROR:{status}", status)
        return {
            "status_code": status,
            "headers": dict(result.get("headers") or {}),
            "body": result.get("body"),
        }

    def request_with_api_key(
        self,
        method: str,
        path: str,
        *,
        api_key: str,
        query: dict[str, Any] | None = None,
        body: dict[str, Any] | list[Any] | None = None,
    ) -> Any:
        return self.request_response_with_api_key(
            method,
            path,
            api_key=api_key,
            query=query,
            body=body,
        )["body"]


APIService = GoogleMapsPlatformAPIService
__all__ = ["GoogleMapsPlatformAPIService", "APIService"]
