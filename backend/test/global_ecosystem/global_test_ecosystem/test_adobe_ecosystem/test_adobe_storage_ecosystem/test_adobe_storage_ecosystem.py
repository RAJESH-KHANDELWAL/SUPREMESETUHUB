"""Offline Adobe storage checks."""

from __future__ import annotations

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "storage", *sys.argv[1:]]))

import json
from importlib import import_module
from pathlib import Path

import pytest

from backend.storage.global_ecosystem.global_storage_ecosystem.adobe_storage_ecosystem.adobe_storage_ecosystem import (
    ADOBE_STORAGE_ECOSYSTEM,
    list_adobe_storage_ecosystems,
)
from backend.storage.global_ecosystem.global_storage_ecosystem.adobe_storage_ecosystem.catalog_api import (
    AdobeStorageCatalog,
)
from backend.storage.global_ecosystem.global_storage_ecosystem.adobe_storage_ecosystem.ecosystem_taxonomy import (
    find_ecosystem,
    list_ecosystems,
    load_taxonomy,
)
from backend.storage.global_ecosystem.global_storage_ecosystem.adobe_storage_ecosystem.service import (
    AdobeStorageEcosystem,
)


def test_catalog_lists_and_filters():
    catalog = AdobeStorageCatalog()
    assert len(catalog.list()) == 9
    assert len(catalog.list("DOCUMENTS")) == 1
    assert catalog.get("frameio") is not None
    assert catalog.get("unknown") is None


def test_health_does_not_claim_external_connection():
    result = AdobeStorageCatalog().health()
    assert result["external_connections_verified"] is False


PACKAGE = (
    Path(__file__).resolve().parents[6]
    / "backend/storage/global_ecosystem/global_storage_ecosystem/adobe_storage_ecosystem"
)


def test_catalog_children_have_unique_ids_and_folders():
    children = list_adobe_storage_ecosystems()
    assert children
    assert len({item["id"] for item in children}) == len(children)
    assert len({item["folder"] for item in children}) == len(children)
    for item in children:
        assert item["folder"].startswith("adobe_")
        assert item["folder"].endswith("_storage_ecosystem")
        assert (PACKAGE / item["folder"] / "README.md").is_file()


def test_catalog_does_not_claim_live_connection():
    assert ADOBE_STORAGE_ECOSYSTEM["live_connection_verified"] is False
    assert all(item["status"] == "CATALOG_SCAFFOLD" for item in ADOBE_STORAGE_ECOSYSTEM["children"])


def test_manifest_matches_catalog():
    manifest = json.loads((PACKAGE / "ecosystem_manifest.json").read_text(encoding="utf-8"))
    folders = [item["folder"] for item in list_adobe_storage_ecosystems()]
    assert manifest["child_ecosystems"] == folders
    assert manifest["external_connection_state"] == "NOT_CONFIGURED"


def test_taxonomy_has_nine_categories():
    taxonomy = load_taxonomy()
    assert taxonomy["ecosystem_id"] == "ADOBE_STORAGE_ECOSYSTEM"
    assert sum(len(group["categories"]) for group in taxonomy["groups"]) == 9


def test_catalog_rows_are_not_connected():
    rows = list_ecosystems()
    assert len(rows) == 9
    assert all(row["status"] == "CATALOG_ONLY" for row in rows)
    assert all(row["external_connection_state"] == "NOT_CONFIGURED" for row in rows)


def test_lookup_by_category():
    assert find_ecosystem("frameio") is not None


def test_identity_and_safe_defaults():
    result = AdobeStorageEcosystem().describe()
    assert result["ecosystem_id"] == "ADOBE_STORAGE_ECOSYSTEM"
    assert result["category_count"] == 9
    assert result["external_connection_verified"] is False
    assert result["storage_operations_enabled"] is False


def test_health_does_not_claim_live_connection():
    result = AdobeStorageEcosystem().health()
    assert result["success"] is True
    assert result["external_connection_verified"] is False


@pytest.fixture(
    params=[
        "cloud_storage_and_collaboration",
        "creative_cloud",
        "creative_cloud_assets",
        "document_cloud",
        "experience_manager_assets",
        "express",
        "frameio",
        "lightroom",
        "workfront",
    ]
)
def category(request):
    return request.param, import_module(
        f"backend.storage.global_ecosystem.global_storage_ecosystem.adobe_storage_ecosystem.adobe_{request.param}_storage_ecosystem"
    )


def record(category, **overrides):
    key, package = category
    values = dict(
        provider_id="adobe", ecosystem_id=key, object_id="sample-object", name="sample", size_bytes=10
    )
    values.update(overrides)
    return package.StorageObjectRecord(**values)


def test_category_identity_and_safe_defaults(category):
    key, package = category
    status = package.StorageEcosystemService().describe()
    assert status["ecosystem_id"] == f"ADOBE_{key.upper()}_STORAGE_ECOSYSTEM"
    assert status["connection_state"] == "NOT_CONFIGURED"
    assert status["provider_product_verified"] is False
    assert status["storage_operations_enabled"] is False


def test_category_health_does_not_claim_external_connection(category):
    key, package = category
    result = package.StorageEcosystemService().health()
    assert result["success"] is True
    assert result["external_connection_verified"] is False
    assert result["external_connections_verified"] is False


def test_record_validation_and_registry_duplicate_guard(category):
    key, package = category
    with pytest.raises(ValueError):
        record(category, object_id="")
    registry = package.StorageMetadataRegistry()
    item = record(
        category,
    )
    registry.register(item)
    with pytest.raises(ValueError, match="DUPLICATE_OBJECT_ID"):
        registry.register(item)


def test_wrong_ecosystem_is_rejected(category):
    key, package = category
    with pytest.raises(ValueError, match="RECORD_PROVIDER_OR_ECOSYSTEM_MISMATCH"):
        package.StorageEcosystemService().register_metadata(record(category, ecosystem_id="wrong"))


def test_category_metadata_model(category):
    key, package = category
    item = package.CategoryRecord("sample-1", "Sample")
    assert item.record_type == key.upper()
