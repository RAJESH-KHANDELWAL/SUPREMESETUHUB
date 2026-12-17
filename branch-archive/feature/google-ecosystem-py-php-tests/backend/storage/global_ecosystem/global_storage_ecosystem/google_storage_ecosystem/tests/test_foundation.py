"""Offline tests for the Google storage taxonomy/catalog root."""
import pytest
from ..ecosystem_models import EcosystemRecord
from ..ecosystem_registry import EcosystemRegistry
from ..ecosystem_service import EcosystemService
from ..service import GoogleStorageEcosystem


def test_root_identity_is_google_storage_ecosystem():
    result = GoogleStorageEcosystem().describe()
    assert result["ecosystem_id"] == "GOOGLE_STORAGE_ECOSYSTEM"
    assert result["provider"] == "GOOGLE"
    assert result["taxonomy_only"] is True
    assert result["storage_operations_enabled"] is False


def test_taxonomy_index_full_integrity():
    result = EcosystemService().validate_catalog()
    assert result["valid"] is True
    assert result["taxonomy_group_count"] == 18
    assert result["taxonomy_category_count"] == 184
    assert result["indexed_folder_count"] == 184
    assert result["unique_folder_count"] == 184
    assert result["missing_category_directories"] == []
    assert result["checks"]["category_directories_exist"] is True
    assert all(result["checks"].values())


def test_category_package_initializers_are_complete():
    import json
    import backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem.ecosystem_service as module

    index = json.loads(module.INDEX_PATH.read_text(encoding="utf-8"))
    required = ("api/__init__.py", "models/__init__.py", "tests/__init__.py")
    missing = [
        f"{row['folder']}/{relative_path}"
        for row in index["folders"]
        for relative_path in required
        if not (module.PACKAGE_DIR / row["folder"] / relative_path).is_file()
    ]
    assert missing == []


def test_missing_category_directory_is_reported(tmp_path, monkeypatch):
    import backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem.ecosystem_service as module

    monkeypatch.setattr(module, "PACKAGE_DIR", tmp_path)
    result = EcosystemService().validate_catalog()
    assert result["valid"] is False
    assert result["checks"]["category_directories_exist"] is False
    assert len(result["missing_category_directories"]) == 184


def test_supplemental_inventory_and_scaffolds_are_complete():
    result = EcosystemService().validate_catalog()
    assert result["supplemental_folder_count"] == 20
    assert result["actual_folder_count"] == 204
    assert result["missing_supplemental_folders"] == []
    assert result["missing_supplemental_scaffolds"] == []
    assert result["unclassified_actual_folders"] == []
    assert result["checks"]["actual_folder_inventory_matches"] is True
    assert result["checks"]["supplemental_scaffolds_complete"] is True


def test_root_support_directory_inventory_is_complete():
    result = EcosystemService().validate_catalog()
    assert result["actual_folder_count"] == 204
    assert result["actual_top_level_directory_count"] == 215
    assert result["root_support_directory_count"] == 11
    assert result["missing_root_support_directories"] == []
    assert result["unclassified_top_level_directories"] == []
    assert result["checks"]["root_top_level_directory_inventory_matches"] is True
    assert result["checks"]["manifest_top_level_directory_count_matches"] is True
    assert result["checks"]["manifest_root_support_directory_count_matches"] is True


def test_missing_supplemental_scaffold_is_reported(tmp_path, monkeypatch):
    import json
    import backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem.ecosystem_service as module

    index = json.loads(module.INDEX_PATH.read_text(encoding="utf-8"))
    supplemental = json.loads(module.SUPPLEMENTAL_PATH.read_text(encoding="utf-8"))
    for row in index["folders"]:
        (tmp_path / row["folder"]).mkdir()
    missing_file = None
    for row in supplemental["folders"]:
        directory = tmp_path / row["folder"]
        directory.mkdir()
        for filename in supplemental["required_scaffold_files"]:
            if missing_file is None and filename == "test_manager.py":
                missing_file = directory / filename
                continue
            (directory / filename).write_text("# scaffold test\\n", encoding="utf-8")

    monkeypatch.setattr(module, "PACKAGE_DIR", tmp_path)
    result = EcosystemService().validate_catalog()
    assert result["valid"] is False
    assert result["checks"]["supplemental_scaffolds_complete"] is False
    assert missing_file is not None
    assert str(missing_file.relative_to(tmp_path)) in result["missing_supplemental_scaffolds"]


def test_health_reports_catalog_consistency_not_provider_connection():
    result = EcosystemService().health()
    assert result["success"] is True
    assert result["status"] == "CATALOG_READY"
    assert result["external_connection_verified"] is False


def test_registry_duplicate_guard():
    registry = EcosystemRegistry()
    row = EcosystemRecord("category-001", "DRIVE", "Drive")
    registry.register(row)
    with pytest.raises(ValueError, match="DUPLICATE_RECORD_ID"):
        registry.register(row)
