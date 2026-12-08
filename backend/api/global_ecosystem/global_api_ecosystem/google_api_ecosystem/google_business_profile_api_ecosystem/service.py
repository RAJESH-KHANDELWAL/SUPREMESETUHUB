"""Google Business Profile REST adapter with explicit OAuth scope and API routing."""
from __future__ import annotations

from typing import Any

from ..transport import GoogleRESTAPIService


BUSINESS_PROFILE_OAUTH_SCOPE = "https://www.googleapis.com/auth/business.manage"

API_ROOTS = {
    "business_information": "https://mybusinessbusinessinformation.googleapis.com/v1",
    "account_management": "https://mybusinessaccountmanagement.googleapis.com/v1",
    "performance": "https://businessprofileperformance.googleapis.com/v1",
    "notifications": "https://mybusinessnotifications.googleapis.com/v1",
    "legacy": "https://mybusiness.googleapis.com/v4",
}


class GoogleBusinessProfileAPIService(GoogleRESTAPIService):
    """OAuth-authenticated access to documented Business Profile API surfaces.

    The caller must obtain consent for BUSINESS_PROFILE_OAUTH_SCOPE and supply
    an access token for each call. Google Cloud project approval and API
    enablement are external prerequisites and are not inferred by this adapter.
    """

    SERVICE_NAME = "Google Business Profile"
    API_ROOT = API_ROOTS["business_information"]
    REQUIRED_OAUTH_SCOPE = BUSINESS_PROFILE_OAUTH_SCOPE
    SUPPORTED_API_SURFACES = tuple(API_ROOTS)

    def request_for_api(
        self,
        api_surface: str,
        method: str,
        path: str,
        *,
        access_token: str,
        query: dict[str, Any] | None = None,
        body: dict[str, Any] | list[Any] | None = None,
    ) -> Any:
        """Route a request only to one of the explicitly listed Google hosts."""
        if not isinstance(api_surface, str) or api_surface not in API_ROOTS:
            raise ValueError("GOOGLE_BUSINESS_PROFILE_API_SURFACE_NOT_SUPPORTED")
        if not isinstance(path, str) or not path.strip():
            raise ValueError("GOOGLE_BUSINESS_PROFILE_API_PATH_REQUIRED")

        endpoint = GoogleRESTAPIService(
            transport=self._transport,
            timeout_seconds=self._timeout_seconds,
        )
        endpoint.API_ROOT = API_ROOTS[api_surface]
        return endpoint.request(
            method,
            path,
            access_token=access_token,
            query=query,
            body=body,
        )

    def list_accounts(
        self, *, access_token: str, page_size: int | None = None,
        page_token: str | None = None,
    ) -> Any:
        query: dict[str, Any] = {}
        if page_size is not None:
            if not isinstance(page_size, int) or isinstance(page_size, bool) or not 1 <= page_size <= 200:
                raise ValueError("GOOGLE_BUSINESS_PROFILE_PAGE_SIZE_OUT_OF_RANGE")
            query["pageSize"] = page_size
        if page_token is not None:
            if not isinstance(page_token, str) or not page_token.strip():
                raise ValueError("GOOGLE_BUSINESS_PROFILE_PAGE_TOKEN_INVALID")
            query["pageToken"] = page_token
        return self.request_for_api(
            "account_management", "GET", "accounts",
            access_token=access_token, query=query,
        )

    def list_locations(
        self, account_id: str, *, access_token: str,
        read_mask: str = "name,title,storefrontAddress",
        page_size: int | None = None, page_token: str | None = None,
    ) -> Any:
        if not isinstance(account_id, str) or not account_id.strip() or "/" in account_id or any(
            ord(char) < 32 or ord(char) == 127 for char in account_id
        ):
            raise ValueError("GOOGLE_BUSINESS_PROFILE_ACCOUNT_ID_INVALID")
        if not isinstance(read_mask, str) or not read_mask.strip():
            raise ValueError("GOOGLE_BUSINESS_PROFILE_READ_MASK_REQUIRED")
        query: dict[str, Any] = {"readMask": read_mask}
        if page_size is not None:
            if not isinstance(page_size, int) or isinstance(page_size, bool) or not 1 <= page_size <= 100:
                raise ValueError("GOOGLE_BUSINESS_PROFILE_PAGE_SIZE_OUT_OF_RANGE")
            query["pageSize"] = page_size
        if page_token is not None:
            if not isinstance(page_token, str) or not page_token.strip():
                raise ValueError("GOOGLE_BUSINESS_PROFILE_PAGE_TOKEN_INVALID")
            query["pageToken"] = page_token
        return self.request_for_api(
            "business_information", "GET", f"accounts/{account_id}/locations",
            access_token=access_token, query=query,
        )


APIService = GoogleBusinessProfileAPIService
__all__ = [
    "GoogleBusinessProfileAPIService",
    "APIService",
    "BUSINESS_PROFILE_OAUTH_SCOPE",
    "API_ROOTS",
]
