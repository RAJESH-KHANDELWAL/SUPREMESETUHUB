"""Tests for source-aligned Google official catalog snapshots."""
import json
from pathlib import Path

from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.official_directory_catalog import get_catalog as get_google_catalog
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.google_cloud_official_catalog import get_catalog as get_cloud_catalog

REPO_ROOT = Path(__file__).resolve().parents[4]
GOOGLE_PRODUCTS_INDEX = (
    REPO_ROOT
    / "backend"
    / "global_ecosystem"
    / "google_ecosystem"
    / "google_official_data"
    / "google_products_folder_index.json"
)
GOOGLE_CORE_ROOT = (
    REPO_ROOT
    / "backend"
    / "core"
    / "global_ecosystem"
    / "global_core_ecosystem"
    / "google_core_ecosystem"
)


def test_google_official_directory_snapshot_matches_canonical_source_index():
    catalog = get_google_catalog()
    source = json.loads(GOOGLE_PRODUCTS_INDEX.read_text(encoding="utf-8"))
    expected_names = [item["display_name"] for item in source["products"]]

    assert catalog["source_url"] == source["source_url"]
    assert catalog["source_snapshot_date"] == source["retrieved_date"]
    assert catalog["count"] == source["folder_count"] == 109
    assert catalog["products"] == expected_names
    assert len(catalog["products"]) == len(set(catalog["products"]))


def test_every_official_directory_entry_has_its_mapped_core_folder():
    source = json.loads(GOOGLE_PRODUCTS_INDEX.read_text(encoding="utf-8"))
    for item in source["products"]:
        folder = item["folder"]
        package_name = (folder if folder.startswith("google_") else f"google_{folder}") + "_core_ecosystem"
        assert (GOOGLE_CORE_ROOT / package_name).is_dir(), item["display_name"]


def test_google_cloud_official_quick_reference_snapshot():
    catalog = get_cloud_catalog()
    assert catalog["source_url"] == "https://docs.cloud.google.com/docs/product-list"
    assert catalog["source_updated"] == "2026-04-22"
    assert catalog["count"] == 138
    assert len(catalog["products"]) == len(set(catalog["products"]))
