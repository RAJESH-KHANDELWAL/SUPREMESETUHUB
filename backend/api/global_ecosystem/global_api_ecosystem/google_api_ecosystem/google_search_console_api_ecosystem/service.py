"""Google Search Console REST API adapter with explicit read-only scope."""
from __future__ import annotations

from datetime import date
import re
from urllib.parse import quote, urlsplit

from ..transport import GoogleRESTAPIService


SEARCH_CONSOLE_READONLY_SCOPE = "https://www.googleapis.com/auth/webmasters.readonly"
SEARCH_CONSOLE_FULL_SCOPE = "https://www.googleapis.com/auth/webmasters"
API_ROOTS = {
    "search_console": "https://www.googleapis.com/webmasters/v3",
    "url_inspection": "https://searchconsole.googleapis.com/v1",
}


def _site_url(value: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("GOOGLE_SEARCH_CONSOLE_SITE_URL_INVALID")
    value = value.strip()
    if value.startswith("sc-domain:"):
        domain = value[len("sc-domain:"):]
        if (
            not domain
            or "/" in domain
            or ":" in domain
            or any(char.isspace() or ord(char) < 32 for char in domain)
        ):
            raise ValueError("GOOGLE_SEARCH_CONSOLE_SITE_URL_INVALID")
        return value
    parsed = urlsplit(value)
    if (
        parsed.scheme not in {"http", "https"}
        or not parsed.netloc
        or parsed.username is not None
        or parsed.password is not None
        or parsed.query
        or parsed.fragment
        or not value.endswith("/")
        or any(ord(char) < 32 for char in value)
    ):
        raise ValueError("GOOGLE_SEARCH_CONSOLE_SITE_URL_INVALID")
    return value


def _required_url(value: str, error_code: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(error_code)
    parsed = urlsplit(value.strip())
    if (
        parsed.scheme not in {"http", "https"}
        or not parsed.netloc
        or parsed.username is not None
        or parsed.password is not None
        or parsed.fragment
        or any(ord(char) < 32 for char in value)
    ):
        raise ValueError(error_code)
    return value.strip()


class GoogleSearchConsoleAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Search Console"
    API_ROOT = API_ROOTS["search_console"]
    REQUIRED_READ_SCOPE = SEARCH_CONSOLE_READONLY_SCOPE

    def _request_surface(
        self,
        surface: str,
        method: str,
        path: str,
        *,
        access_token: str,
        query: dict | None = None,
        body: dict | list | None = None,
    ):
        if not isinstance(surface, str) or surface not in API_ROOTS:
            raise ValueError("GOOGLE_SEARCH_CONSOLE_API_SURFACE_NOT_SUPPORTED")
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

    def list_sites(self, *, access_token: str):
        """List Search Console properties visible to the OAuth principal."""
        return self._request_surface(
            "search_console", "GET", "sites", access_token=access_token
        )

    def get_site(self, site_url: str, *, access_token: str):
        site = _site_url(site_url)
        return self._request_surface(
            "search_console",
            "GET",
            f"sites/{quote(site, safe='')}",
            access_token=access_token,
        )

    def query_search_analytics(
        self,
        site_url: str,
        request_body: dict,
        *,
        access_token: str,
    ):
        """Query Search Analytics with bounded row pagination."""
        site = _site_url(site_url)
        if not isinstance(request_body, dict) or not request_body:
            raise ValueError("GOOGLE_SEARCH_CONSOLE_QUERY_MUST_BE_NONEMPTY_OBJECT")
        start_date = request_body.get("startDate")
        end_date = request_body.get("endDate")
        if (
            not isinstance(start_date, str)
            or not re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}", start_date)
            or not isinstance(end_date, str)
            or not re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}", end_date)
        ):
            raise ValueError("GOOGLE_SEARCH_CONSOLE_DATE_RANGE_INVALID")
        try:
            parsed_start = date.fromisoformat(start_date)
            parsed_end = date.fromisoformat(end_date)
        except ValueError:
            raise ValueError("GOOGLE_SEARCH_CONSOLE_DATE_RANGE_INVALID") from None
        if parsed_end < parsed_start:
            raise ValueError("GOOGLE_SEARCH_CONSOLE_DATE_RANGE_INVALID")
        row_limit = request_body.get("rowLimit", 1000)
        start_row = request_body.get("startRow", 0)
        if (
            not isinstance(row_limit, int)
            or isinstance(row_limit, bool)
            or not 1 <= row_limit <= 25000
        ):
            raise ValueError("GOOGLE_SEARCH_CONSOLE_ROW_LIMIT_OUT_OF_RANGE")
        if not isinstance(start_row, int) or isinstance(start_row, bool) or start_row < 0:
            raise ValueError("GOOGLE_SEARCH_CONSOLE_START_ROW_INVALID")
        return self._request_surface(
            "search_console",
            "POST",
            f"sites/{quote(site, safe='')}/searchAnalytics/query",
            access_token=access_token,
            body=request_body,
        )

    def list_sitemaps(
        self,
        site_url: str,
        *,
        access_token: str,
        sitemap_index: str | None = None,
    ):
        site = _site_url(site_url)
        query = None
        if sitemap_index is not None:
            query = {
                "sitemapIndex": _required_url(
                    sitemap_index, "GOOGLE_SEARCH_CONSOLE_SITEMAP_INDEX_URL_INVALID"
                )
            }
        return self._request_surface(
            "search_console",
            "GET",
            f"sites/{quote(site, safe='')}/sitemaps",
            access_token=access_token,
            query=query,
        )

    def get_sitemap(
        self,
        site_url: str,
        feedpath: str,
        *,
        access_token: str,
    ):
        site = _site_url(site_url)
        sitemap = _required_url(
            feedpath, "GOOGLE_SEARCH_CONSOLE_SITEMAP_URL_INVALID"
        )
        return self._request_surface(
            "search_console",
            "GET",
            f"sites/{quote(site, safe='')}/sitemaps/{quote(sitemap, safe='')}",
            access_token=access_token,
        )

    def inspect_url(
        self,
        inspection_url: str,
        site_url: str,
        *,
        access_token: str,
        language_code: str = "en-US",
    ):
        """Inspect the indexed version of a URL; this is not a live-page test."""
        inspection = _required_url(
            inspection_url, "GOOGLE_SEARCH_CONSOLE_INSPECTION_URL_INVALID"
        )
        site = _site_url(site_url)
        if not isinstance(language_code, str) or not language_code.strip():
            raise ValueError("GOOGLE_SEARCH_CONSOLE_LANGUAGE_CODE_INVALID")
        if not inspection.startswith(("http://", "https://")):
            raise ValueError("GOOGLE_SEARCH_CONSOLE_INSPECTION_URL_INVALID")
        inspection_host = (urlsplit(inspection).hostname or "").lower()
        if site.startswith("sc-domain:"):
            domain = site[len("sc-domain:"):].lower()
            if inspection_host != domain and not inspection_host.endswith("." + domain):
                raise ValueError("GOOGLE_SEARCH_CONSOLE_INSPECTION_URL_OUTSIDE_PROPERTY")
        elif not inspection.startswith(site):
            raise ValueError("GOOGLE_SEARCH_CONSOLE_INSPECTION_URL_OUTSIDE_PROPERTY")
        return self._request_surface(
            "url_inspection",
            "POST",
            "urlInspection/index:inspect",
            access_token=access_token,
            body={
                "inspectionUrl": inspection,
                "siteUrl": site,
                "languageCode": language_code.strip(),
            },
        )


APIService = GoogleSearchConsoleAPIService
__all__ = [
    "GoogleSearchConsoleAPIService",
    "APIService",
    "SEARCH_CONSOLE_READONLY_SCOPE",
    "SEARCH_CONSOLE_FULL_SCOPE",
    "API_ROOTS",
]
