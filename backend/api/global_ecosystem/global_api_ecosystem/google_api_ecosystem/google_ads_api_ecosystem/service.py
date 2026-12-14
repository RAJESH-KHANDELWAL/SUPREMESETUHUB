"""Google Ads API v26 REST adapter with account-aware request headers."""
from __future__ import annotations

import re
from typing import Any

from ..transport import GoogleRESTAPIService


_CUSTOMER_ID = re.compile(r"^[0-9]{10}$")


def _normalize_customer_id(value: str, *, field: str) -> str:
    if not isinstance(value, str):
        raise ValueError(f"GOOGLE_ADS_{field}_MUST_BE_10_DIGITS")
    normalized = value.replace("-", "")
    if not _CUSTOMER_ID.fullmatch(normalized):
        raise ValueError(f"GOOGLE_ADS_{field}_MUST_BE_10_DIGITS")
    return normalized


class GoogleAdsAPIService(GoogleRESTAPIService):
    """Thin REST adapter; OAuth credentials are supplied by the host per call."""

    SERVICE_NAME = "Google Ads"
    API_VERSION = "v26"
    API_ROOT = f"https://googleads.googleapis.com/{API_VERSION}"

    def request_for_customer(
        self,
        method: str,
        customer_id: str,
        path: str,
        *,
        access_token: str,
        login_customer_id: str | None = None,
        query: dict[str, Any] | None = None,
        body: dict[str, Any] | list[Any] | None = None,
    ) -> Any:
        """Call a customer-scoped Ads REST method using an OAuth bearer token.

        Developer tokens are intentionally not required: Google sunset them
        on 2026-09-09 and now derives API access level from the OAuth project.
        A login customer ID is included only for manager-account access.
        """
        operating_customer = _normalize_customer_id(
            customer_id, field="CUSTOMER_ID"
        )
        if not isinstance(path, str) or not path.strip():
            raise ValueError("GOOGLE_ADS_METHOD_PATH_REQUIRED")
        relative_path = path.strip().lstrip("/")
        if relative_path.startswith("customers/"):
            raise ValueError("GOOGLE_ADS_CUSTOMER_PATH_MUST_NOT_DUPLICATE_CUSTOMER_ID")

        headers: dict[str, str] = {}
        if login_customer_id is not None:
            headers["login-customer-id"] = _normalize_customer_id(
                login_customer_id, field="LOGIN_CUSTOMER_ID"
            )

        return self.request(
            method,
            f"customers/{operating_customer}/{relative_path}",
            access_token=access_token,
            query=query,
            body=body,
            headers=headers,
        )


APIService = GoogleAdsAPIService
__all__ = ["GoogleAdsAPIService", "APIService"]
