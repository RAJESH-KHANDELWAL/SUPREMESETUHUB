"""Google Analytics Data and Admin API REST adapter."""
from __future__ import annotations

from typing import Any

from ..transport import GoogleRESTAPIService


ANALYTICS_READONLY_SCOPE = "https://www.googleapis.com/auth/analytics.readonly"
ANALYTICS_EDIT_SCOPE = "https://www.googleapis.com/auth/analytics.edit"

API_ROOTS = {
    "data": "https://analyticsdata.googleapis.com/v1beta",
    "admin": "https://analyticsadmin.googleapis.com/v1beta",
}


def _numeric_resource_id(value: str, *, error_code: str) -> str:
    if not isinstance(value, str) or not value.isascii() or not value.isdigit():
        raise ValueError(error_code)
    return value


class GoogleAnalyticsAPIService(GoogleRESTAPIService):
    """Small explicit surface for GA4 reporting and account/property discovery.

    The host application must obtain OAuth consent with the required scope and
    provide the resulting access token for each request. This adapter does not
    store credentials or claim that a property is connected.
    """

    SERVICE_NAME = "Google Analytics Data and Admin"
    API_ROOT = API_ROOTS["data"]
    REQUIRED_READ_SCOPE = ANALYTICS_READONLY_SCOPE
    SUPPORTED_API_SURFACES = tuple(API_ROOTS)

    def _request_surface(
        self,
        surface: str,
        method: str,
        path: str,
        *,
        access_token: str,
        query: dict[str, Any] | None = None,
        body: dict[str, Any] | list[Any] | None = None,
    ) -> Any:
        if not isinstance(surface, str) or surface not in API_ROOTS:
            raise ValueError("GOOGLE_ANALYTICS_API_SURFACE_NOT_SUPPORTED")
        endpoint = GoogleRESTAPIService(
            transport=self._transport,
            timeout_seconds=self._timeout_seconds,
        )
        endpoint.API_ROOT = API_ROOTS[surface]
        return endpoint.request(
            method,
            path,
            access_token=access_token,
            query=query,
            body=body,
        )

    def run_report(
        self,
        property_id: str,
        report_request: dict[str, Any],
        *,
        access_token: str,
    ) -> Any:
        """Run a GA4 Data API report for one numeric property ID."""
        property_id = _numeric_resource_id(
            property_id, error_code="GOOGLE_ANALYTICS_PROPERTY_ID_INVALID"
        )
        if not isinstance(report_request, dict) or not report_request:
            raise ValueError("GOOGLE_ANALYTICS_REPORT_REQUEST_MUST_BE_NONEMPTY_OBJECT")
        return self._request_surface(
            "data",
            "POST",
            f"properties/{property_id}:runReport",
            access_token=access_token,
            body=report_request,
        )

    def list_accounts(
        self,
        *,
        access_token: str,
        page_size: int | None = None,
        page_token: str | None = None,
        show_deleted: bool = False,
    ) -> Any:
        """List Analytics accounts accessible to the OAuth principal."""
        query: dict[str, Any] = {}
        if page_size is not None:
            if not isinstance(page_size, int) or isinstance(page_size, bool) or not 1 <= page_size <= 200:
                raise ValueError("GOOGLE_ANALYTICS_PAGE_SIZE_OUT_OF_RANGE")
            query["pageSize"] = page_size
        if page_token is not None:
            if not isinstance(page_token, str) or not page_token.strip():
                raise ValueError("GOOGLE_ANALYTICS_PAGE_TOKEN_INVALID")
            query["pageToken"] = page_token
        if not isinstance(show_deleted, bool):
            raise ValueError("GOOGLE_ANALYTICS_SHOW_DELETED_MUST_BE_BOOLEAN")
        if show_deleted:
            query["showDeleted"] = "true"
        return self._request_surface(
            "admin", "GET", "accounts", access_token=access_token, query=query
        )

    def list_properties(
        self,
        account_id: str,
        *,
        access_token: str,
        page_size: int | None = None,
        page_token: str | None = None,
        show_deleted: bool = False,
    ) -> Any:
        """List GA properties under an account using the Admin API."""
        account_id = _numeric_resource_id(
            account_id, error_code="GOOGLE_ANALYTICS_ACCOUNT_ID_INVALID"
        )
        query: dict[str, Any] = {"filter": f"parent:accounts/{account_id}"}
        if page_size is not None:
            if not isinstance(page_size, int) or isinstance(page_size, bool) or not 1 <= page_size <= 200:
                raise ValueError("GOOGLE_ANALYTICS_PAGE_SIZE_OUT_OF_RANGE")
            query["pageSize"] = page_size
        if page_token is not None:
            if not isinstance(page_token, str) or not page_token.strip():
                raise ValueError("GOOGLE_ANALYTICS_PAGE_TOKEN_INVALID")
            query["pageToken"] = page_token
        if not isinstance(show_deleted, bool):
            raise ValueError("GOOGLE_ANALYTICS_SHOW_DELETED_MUST_BE_BOOLEAN")
        if show_deleted:
            query["showDeleted"] = "true"
        return self._request_surface(
            "admin", "GET", "properties", access_token=access_token, query=query
        )


APIService = GoogleAnalyticsAPIService
__all__ = [
    "GoogleAnalyticsAPIService",
    "APIService",
    "ANALYTICS_READONLY_SCOPE",
    "ANALYTICS_EDIT_SCOPE",
    "API_ROOTS",
]
