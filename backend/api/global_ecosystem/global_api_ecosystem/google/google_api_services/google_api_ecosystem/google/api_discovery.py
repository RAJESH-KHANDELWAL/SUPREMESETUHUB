"""Read-only client for Google's official API Discovery directory."""
from __future__ import annotations

import json
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen


class GoogleAPIDiscoveryError(RuntimeError):
    """Sanitized error raised when Google's public API directory cannot be read."""


class GoogleAPIDiscoveryService:
    DIRECTORY_URL = "https://discovery.googleapis.com/discovery/v1/apis"
    TIMEOUT_SECONDS = 20

    def list_apis(self, *, preferred: bool = False, name: str | None = None) -> dict[str, Any]:
        query: dict[str, str] = {"preferred": "true" if preferred else "false"}
        if name:
            query["name"] = name.strip()
        url = self.DIRECTORY_URL + "?" + urlencode(query)
        request = Request(url, headers={"Accept": "application/json"})
        try:
            with urlopen(request, timeout=self.TIMEOUT_SECONDS) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            raise GoogleAPIDiscoveryError(f"GOOGLE_DISCOVERY_HTTP_ERROR:{exc.code}") from None
        except (URLError, TimeoutError):
            raise GoogleAPIDiscoveryError("GOOGLE_DISCOVERY_NETWORK_ERROR") from None
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise GoogleAPIDiscoveryError("GOOGLE_DISCOVERY_INVALID_JSON") from None
        items = payload.get("items")
        if not isinstance(items, list):
            raise GoogleAPIDiscoveryError("GOOGLE_DISCOVERY_ITEMS_MISSING")
        normalized = []
        for item in items:
            if not isinstance(item, dict) or not item.get("id") or not item.get("name") or not item.get("version"):
                continue
            normalized.append({
                "id": item["id"],
                "name": item["name"],
                "version": item["version"],
                "title": item.get("title"),
                "description": item.get("description"),
                "discovery_rest_url": item.get("discoveryRestUrl"),
                "documentation_url": item.get("documentationLink"),
                "preferred": item.get("preferred", False),
                "labels": list(item.get("labels") or []),
            })
        return {
            "success": True,
            "source": self.DIRECTORY_URL,
            "coverage_scope": (
                "APIs and versions published in Google's Discovery directory; "
                "this does not enumerate every Google product SDK, private API or non-Discovery surface."
            ),
            "discovery_version": payload.get("discoveryVersion"),
            "api_count": len(normalized),
            "unique_api_count": len({item["name"] for item in normalized}),
            "apis": normalized,
        }

    def get_discovery_document(self, discovery_url: str) -> dict[str, Any]:
        parsed = urlsplit(discovery_url)
        allowed_host = (
            parsed.scheme == "https"
            and parsed.hostname is not None
            and (
                parsed.hostname.endswith(".googleapis.com")
                or parsed.hostname in {"googleapis.com", "www.googleapis.com"}
            )
        )
        if not allowed_host:
            raise ValueError("GOOGLE_DISCOVERY_URL_MUST_USE_GOOGLE_HTTPS_HOST")
        request = Request(discovery_url, headers={"Accept": "application/json"})
        try:
            with urlopen(request, timeout=self.TIMEOUT_SECONDS) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            raise GoogleAPIDiscoveryError(f"GOOGLE_DISCOVERY_DOCUMENT_HTTP_ERROR:{exc.code}") from None
        except (URLError, TimeoutError):
            raise GoogleAPIDiscoveryError("GOOGLE_DISCOVERY_DOCUMENT_NETWORK_ERROR") from None
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise GoogleAPIDiscoveryError("GOOGLE_DISCOVERY_DOCUMENT_INVALID_JSON") from None
        if not isinstance(payload, dict):
            raise GoogleAPIDiscoveryError("GOOGLE_DISCOVERY_DOCUMENT_INVALID_SHAPE")
        return payload


__all__ = ["GoogleAPIDiscoveryError", "GoogleAPIDiscoveryService"]
