#!/usr/bin/env python3
"""Fetch and normalize selected official Google catalogues.

This tool stores source snapshots for review. It does not infer ownership,
lifecycle, product identity, or layer mappings, and never generates folders.
Python 3.10+, standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

USER_AGENT = "SUPREMESETUHUB-GoogleOfficialInventory/1.0 (+https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB)"
API_DISCOVERY_URL = "https://discovery.googleapis.com/discovery/v1/apis"
CLOUD_PRODUCTS_URL = "https://docs.cloud.google.com/docs/product-list"
ABOUT_PRODUCTS_URL = "https://about.google/intl/i/products/"
MAPS_APIS_URL = "https://developers.google.com/maps/apis-by-platform"
WORKSPACE_PRODUCTS_URL = "https://developers.google.com/workspace/products"
DEVELOPER_PRODUCTS_URL = "https://developers.google.com/products"
DEVELOPER_DEVELOP_URL = "https://developers.google.com/products/develop/"
FIREBASE_BUILD_URL = "https://firebase.google.com/products-build"
FIREBASE_RUN_URL = "https://firebase.google.com/products-run"
ANDROID_PACKAGE_INDEX_URL = "https://developers.google.com/android/reference/packages"


def fetch_bytes(url: str, timeout: int = 45) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json,text/html;q=0.9,*/*;q=0.8"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        if response.status != 200:
            raise RuntimeError(f"HTTP {response.status}: {url}")
        return response.read()


def fetch_json(url: str) -> dict[str, Any]:
    return json.loads(fetch_bytes(url).decode("utf-8"))


def stable_id(value: str) -> str:
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", value.lower())).strip("-")


class CatalogueHTMLParser(HTMLParser):
    """Collect visible link labels with their nearest preceding heading."""
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.heading_level: int | None = None
        self.heading_text: list[str] = []
        self.current_category = "Uncategorized"
        self.anchor: dict[str, Any] | None = None
        self.records: list[dict[str, str]] = []
        self.content_depth = 0
        self.saw_content_container = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_dict = dict(attrs)
        if tag in {"main", "article"}:
            self.content_depth += 1
            self.saw_content_container = True
        if tag in {"h1", "h2", "h3"}:
            self.heading_level = int(tag[1])
            self.heading_text = []
        elif tag == "a" and attrs_dict.get("href"):
            self.anchor = {"href": attrs_dict["href"], "text": [], "in_content": self.content_depth > 0}

    def handle_data(self, data: str) -> None:
        if self.heading_level is not None:
            self.heading_text.append(data)
        if self.anchor is not None:
            self.anchor["text"].append(data)

    def close(self) -> None:
        super().close()
        if self.saw_content_container:
            self.records = [row for row in self.records if row.get("_in_content")]
        for row in self.records:
            row.pop("_in_content", None)

    def handle_endtag(self, tag: str) -> None:
        if self.heading_level is not None and tag == f"h{self.heading_level}":
            text = " ".join(" ".join(self.heading_text).split())
            if text:
                self.current_category = text
            self.heading_level = None
            self.heading_text = []
        if tag == "a" and self.anchor is not None:
            label = " ".join(" ".join(self.anchor["text"]).split())
            href = self.anchor["href"].strip()
            if label and href:
                self.records.append({"name": label, "url": href, "category": self.current_category, "_in_content": self.anchor["in_content"]})
            self.anchor = None
        if tag in {"main", "article"} and self.content_depth > 0:
            self.content_depth -= 1


def fetch_api_discovery_all_pages() -> tuple[list[dict[str, Any]], list[str]]:
    """Fetch every page exposed by the Discovery Directory API."""
    items: list[dict[str, Any]] = []
    page_tokens: list[str] = []
    token: str | None = None
    while True:
        url = API_DISCOVERY_URL
        if token:
            from urllib.parse import urlencode
            url = f"{API_DISCOVERY_URL}?{urlencode({'pageToken': token})}"
        page = fetch_json(url)
        items.extend(page.get("items", []))
        token = page.get("nextPageToken")
        if not token:
            break
        if token in page_tokens:
            raise RuntimeError("API Discovery pagination repeated a page token")
        page_tokens.append(token)
    return items, page_tokens


def normalize_api_discovery(data: dict[str, Any], retrieved_at: str) -> dict[str, Any]:
    items = data.get("items", [])
    records = []
    for item in items:
        name = str(item.get("name", "")).strip()
        version = str(item.get("version", "")).strip()
        if not name or not version:
            continue
        records.append({
            "canonical_candidate_id": f"google-api:{stable_id(name)}:{stable_id(version)}",
            "api_name": name,
            "api_version": version,
            "title": item.get("title"),
            "description": item.get("description"),
            "discovery_rest_url": item.get("discoveryRestUrl"),
            "documentation_link": item.get("documentationLink"),
            "preferred": bool(item.get("preferred", False)),
            "source_id": "google_api_discovery",
            "entity_type": "api_version",
            "verification_status": "OFFICIAL_DISCOVERY_DIRECTORY_RECORD",
        })
    return {
        "schema_version": "1.0.0",
        "source_id": "google_api_discovery",
        "source_url": API_DISCOVERY_URL,
        "retrieved_at_utc": retrieved_at,
        "source_kind": "machine_readable_api_directory",
        "source_total_items": len(items),
        "normalized_api_version_records": len(records),
        "next_page_token": data.get("nextPageToken"),
        "pagination_note": "This normalization accepts one complete aggregated page set; fetch_api_discovery_all_pages() retrieves all pages.",
        "records": records,
        "count_semantics": "API version records, not product/service count. One API can expose multiple versions.",
    }


def normalize_html_catalogue(url: str, source_id: str, retrieved_at: str) -> dict[str, Any]:
    raw = fetch_bytes(url).decode("utf-8", errors="replace")
    parser = CatalogueHTMLParser()
    parser.feed(raw)
    parser.close()
    seen: set[tuple[str, str]] = set()
    records = []
    for row in parser.records:
        key = (row["name"].casefold(), row["url"])
        if key in seen:
            continue
        seen.add(key)
        records.append({
            "canonical_candidate_id": f"{source_id}:{stable_id(row['name'])}",
            "official_name": row["name"],
            "official_detail_url": urljoin(url, row["url"]),
            "source_category": row["category"],
            "source_id": source_id,
            "entity_type": "unclassified_directory_entry",
            "verification_status": "SOURCE_LINK_CAPTURED_REQUIRES_CLASSIFICATION",
        })
    return {
        "schema_version": "1.0.0",
        "source_id": source_id,
        "source_url": url,
        "retrieved_at_utc": retrieved_at,
        "source_kind": "html_link_catalogue",
        "raw_link_count": len(parser.records),
        "unique_name_url_pairs": len(records),
        "records": records,
        "warnings": [
            "HTML structure can change; compare counts and diffs with the previous snapshot.",
            "Directory entries are not automatically products; classify programs, features, documentation and partner links separately.",
            "Link presence does not prove Google ownership or current lifecycle.",
        ],
    }



def normalize_android_package_index(html: str, retrieved_at: str) -> dict[str, Any]:
    """Extract package namespace identifiers, never Java classes or product claims."""
    pattern = r"\b(?:com\.google\.(?:android\.gms|android\.vending|mlkit)|com\.google\.ads\.interactivemedia)(?:\.[A-Za-z0-9_]+)+"
    package_names = sorted(set(re.findall(pattern, html)))
    records = [{
        "canonical_candidate_id": f"google-play-services-package:{stable_id(name)}",
        "package_namespace": name,
        "source_id": "google_play_services_package_index",
        "entity_type": "java_package_namespace",
        "verification_status": "OFFICIAL_REFERENCE_PACKAGE_NAMESPACE",
        "ownership_note": "Namespace/package reference only; not an independent product or SDK dependency."
    } for name in package_names]
    return {
        "schema_version": "1.0.0",
        "source_id": "google_play_services_package_index",
        "source_url": ANDROID_PACKAGE_INDEX_URL,
        "retrieved_at_utc": retrieved_at,
        "source_kind": "official_android_reference_package_index",
        "record_count": len(records),
        "records": records,
        "count_semantics": "Distinct package namespace strings extracted from the official reference page; not products, APIs, SDK dependencies, or class counts.",
        "warnings": [
            "Package namespaces can be nested and overlap; do not sum with dependency catalogue entries.",
            "A namespace is not automatically a separately installable SDK or product.",
            "Package index membership does not prove current lifecycle or independent ownership."
        ]
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="google_official_data/source_refresh")
    parser.add_argument("--source", choices=["api-discovery", "cloud-docs", "about-products", "maps-platform", "workspace-products", "developer-products", "developer-develop", "firebase-build", "firebase-run", "android-package-index", "all"], default="all")
    args = parser.parse_args()
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    retrieved = datetime.now(timezone.utc).isoformat()
    tasks = {
        "api-discovery": lambda: normalize_api_discovery({"items": fetch_api_discovery_all_pages()[0]}, retrieved),
        "cloud-docs": lambda: normalize_html_catalogue(CLOUD_PRODUCTS_URL, "google_cloud_documentation_catalog", retrieved),
        "about-products": lambda: normalize_html_catalogue(ABOUT_PRODUCTS_URL, "google_products_directory", retrieved),
        "maps-platform": lambda: normalize_html_catalogue(MAPS_APIS_URL, "google_maps_apis", retrieved),
        "workspace-products": lambda: normalize_html_catalogue(WORKSPACE_PRODUCTS_URL, "google_workspace_developer_products", retrieved),
        "developer-products": lambda: normalize_html_catalogue(DEVELOPER_PRODUCTS_URL, "google_developer_products", retrieved),
        "developer-develop": lambda: normalize_html_catalogue(DEVELOPER_DEVELOP_URL, "google_developer_develop_directory", retrieved),
        "firebase-build": lambda: normalize_html_catalogue(FIREBASE_BUILD_URL, "firebase_products_build", retrieved),
        "firebase-run": lambda: normalize_html_catalogue(FIREBASE_RUN_URL, "firebase_products_run", retrieved),
        "android-package-index": lambda: normalize_android_package_index(fetch_bytes(ANDROID_PACKAGE_INDEX_URL).decode("utf-8", errors="replace"), retrieved),
    }
    selected = tasks if args.source == "all" else {args.source: tasks[args.source]}
    failures = []
    for name, action in selected.items():
        try:
            result = action()
            target = output / f"{name}.json"
            target.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"OK {name}: {len(result.get('records', []))} records -> {target}")
        except (OSError, ValueError, urllib.error.URLError, RuntimeError) as exc:
            failures.append((name, str(exc)))
            print(f"ERROR {name}: {exc}", file=sys.stderr)
    if failures:
        print(json.dumps({"failed_sources": failures}, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
