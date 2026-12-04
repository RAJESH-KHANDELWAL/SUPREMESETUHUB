"""Read-only manager for four source-scoped Google official catalogues."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
FILES = {
    "google_products_directory": "google_products_directory.json",
    "google_cloud_commercial_catalog": "google_cloud_commercial_catalog.json",
    "google_cloud_documentation_product_list": "google_cloud_documentation_product_list.json",
    "google_api_discovery_directory": "google_api_discovery_directory.json",
}

def load_catalogs():
    result = {}
    for catalog_id, filename in FILES.items():
        with (ROOT / filename).open("r", encoding="utf-8") as stream:
            result[catalog_id] = json.load(stream)
    return result

def status():
    catalogs = load_catalogs()
    products = catalogs["google_products_directory"].get("deduplicated", {})
    cloud = catalogs["google_cloud_commercial_catalog"]
    docs = catalogs["google_cloud_documentation_product_list"]
    api = catalogs["google_api_discovery_directory"]
    return {
        "provider": "Google",
        "catalogue_count": len(catalogs),
        "source_scoped_counts": {
            "google_products_directory": products.get("count"),
            "google_cloud_commercial_visible_partial_entries": len(cloud.get("items", [])),
            "google_cloud_official_headline": cloud.get("official_headline"),
            "google_cloud_documentation_entries": docs.get("product_count"),
            "google_api_discovery_entries": api.get("api_version_entry_count", api.get("count")),
        },
        "snapshot_status": {key: value.get("snapshot_status") for key, value in catalogs.items()},
        "single_google_wide_total": None,
        "live_fetch_performed": False,
        "counting_policy": "Do not sum overlapping catalogues or API-version records."
    }

if __name__ == "__main__":
    print(json.dumps(status(), indent=2))
