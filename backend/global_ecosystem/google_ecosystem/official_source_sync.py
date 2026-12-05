"""Fetch Google-owned public catalogs into dated, source-scoped JSON snapshots.

Importing this module performs no network requests. Network access occurs only when
sync_source() or sync_all() is explicitly called. Each source is isolated: a failed
refresh does not delete or overwrite another source's last successful snapshot.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "official_data"
REGISTRY_PATH = ROOT / "official_source_registry.json"
TIMEOUT_SECONDS = 45
USER_AGENT = "SUPREMESETUHUB-Google-Official-Catalog-Sync/1.1"

# Google-owned source families only. Third-party destinations are excluded.
ALLOWED_HOST_SUFFIXES = (
    "google.com",
    "googleapis.com",
    "google.dev",
    "google",
    "android.com",
    "youtube.com",
)

def _load_sources() -> dict[str, str]:
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    return {
        item["id"]: item["url"]
        for item in registry.get("sources", [])
        if item.get("sync_enabled") is True
    }

SOURCES = _load_sources()


class CatalogHTMLParser(HTMLParser):
    """Extract visible headings and links; do not infer a product taxonomy."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.heading_level = None
        self.heading_parts: list[str] = []
        self.anchor_href = None
        self.anchor_parts: list[str] = []
        self.records: list[dict[str, str]] = []
        self.headings: list[str] = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in {"h1", "h2", "h3", "h4"}:
            self.heading_level = int(tag[1])
            self.heading_parts = []
        elif tag == "a":
            self.anchor_href = attrs.get("href")
            self.anchor_parts = []

    def handle_data(self, data):
        if self.heading_level is not None:
            self.heading_parts.append(data)
        if self.anchor_href is not None:
            self.anchor_parts.append(data)

    def handle_endtag(self, tag):
        if tag in {"h1", "h2", "h3", "h4"} and self.heading_level is not None:
            heading = " ".join(" ".join(self.heading_parts).split())
            if heading:
                self.headings.append(heading)
            self.heading_level = None
            self.heading_parts = []
        elif tag == "a" and self.anchor_href is not None:
            label = " ".join(" ".join(self.anchor_parts).split())
            href = self.anchor_href.strip()
            if label and href:
                self.records.append({"name": label, "url": href})
            self.anchor_href = None
            self.anchor_parts = []


def _fetch(url: str) -> tuple[str, str]:
    request = Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/json"},
    )
    with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace"), response.headers.get(
            "Content-Type", ""
        )


def _is_official_google_url(url: str) -> bool:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    return (
        parsed.scheme == "https"
        and bool(host)
        and any(host == suffix or host.endswith("." + suffix)
                for suffix in ALLOWED_HOST_SUFFIXES)
    )


def _normalize_html(source_id: str, body: str):
    if source_id not in SOURCES:
        raise KeyError(f"Unknown Google official source: {source_id}")
    parser = CatalogHTMLParser()
    parser.feed(body)
    output = []
    seen = set()
    for row in parser.records:
        absolute = urljoin(SOURCES[source_id], row["url"])
        if not _is_official_google_url(absolute):
            continue
        key = (row["name"].casefold(), absolute.rstrip("/"))
        if key in seen:
            continue
        seen.add(key)
        output.append({
            "name": row["name"],
            "url": absolute,
            "source_category": None,
            "category_note": "Not inferred; source headings are retained separately.",
        })
    return output, parser.headings


def _normalize_api_discovery(payload: dict[str, Any]):
    records = []
    for item in payload.get("items", []):
        records.append({
            "name": item.get("name"),
            "api_id": item.get("id"),
            "version": item.get("version"),
            "revision": item.get("revision"),
            "title": item.get("title"),
            "description": item.get("description"),
            "documentation_url": item.get("documentationLink"),
            "discovery_document_url": item.get("discoveryRestUrl"),
            "preferred": item.get("preferred"),
            "kind": item.get("kind"),
            "count_semantics": "one API/version directory record; not a product count",
        })
    return records


def sync_source(source_id: str):
    """Fetch one official source and persist a dated JSON snapshot."""
    if source_id not in SOURCES:
        raise KeyError(f"Unknown or disabled Google official source: {source_id}")
    url = SOURCES[source_id]
    body, content_type = _fetch(url)
    if source_id == "google_api_discovery":
        payload = json.loads(body)
        records = _normalize_api_discovery(payload)
        metadata = {
            "kind": payload.get("kind"),
            "discovery_version": payload.get("discoveryVersion"),
            "api_version_records": len(records),
        }
        count_semantics = "API/version records"
    else:
        records, headings = _normalize_html(source_id, body)
        metadata = {
            "headings": headings,
            "extracted_official_links": len(records),
            "note": "Links are source evidence, not proof of separate commercial products.",
        }
        count_semantics = "official Google-hosted links extracted from this source page"

    snapshot = {
        "provider": "Google",
        "source_id": source_id,
        "source_url": url,
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "content_type": content_type,
        "record_count": len(records),
        "count_semantics": count_semantics,
        "metadata": metadata,
        "records": records,
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    destination = OUTPUT_DIR / f"{source_id}.json"
    temporary = destination.with_suffix(".json.tmp")
    temporary.write_text(
        json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary.replace(destination)
    return {
        "source_id": source_id,
        "path": str(destination.relative_to(ROOT)),
        "record_count": len(records),
        "retrieved_at_utc": snapshot["retrieved_at_utc"],
    }


def sync_all():
    """Refresh each registered source independently; report per-source failures."""
    results, errors = [], []
    for source_id in SOURCES:
        try:
            results.append(sync_source(source_id))
        except Exception as exc:
            errors.append({
                "source_id": source_id,
                "error_type": type(exc).__name__,
                "message": str(exc),
            })
    return {
        "provider": "Google",
        "source_count": len(SOURCES),
        "successful_sources": len(results),
        "failed_sources": len(errors),
        "results": results,
        "errors": errors,
        "global_product_total": None,
        "note": "Do not sum overlapping directories; API Discovery records are API/version pairs.",
    }


if __name__ == "__main__":
    print(json.dumps(sync_all(), ensure_ascii=False, indent=2))
