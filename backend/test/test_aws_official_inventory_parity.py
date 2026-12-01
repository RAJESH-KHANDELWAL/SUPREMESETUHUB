"""AWS official service-reference inventory and Python/PHP manager parity tests."""
from __future__ import annotations
import importlib
import json
from pathlib import Path

from backend.api.global_ecosystem.global_api_ecosystem.aws_api_ecosystem import AWS_API_ECOSYSTEM
from backend.api.global_ecosystem.global_api_ecosystem.aws_api_ecosystem.manager import get_manager as get_api_manager
from backend.core.global_ecosystem.global_core_ecosystem.aws_core_ecosystem.catalog import get_aws_core_catalog
from backend.core.global_ecosystem.global_core_ecosystem.aws_core_ecosystem.manager import get_manager as get_core_manager

ROOT=Path(__file__).resolve().parents[2]
API_ROOT=ROOT/"backend/api/global_ecosystem/global_api_ecosystem/aws_api_ecosystem"
CORE_ROOT=ROOT/"backend/core/global_ecosystem/global_core_ecosystem/aws_core_ecosystem"
SHARED=("compatibility","configuration","contracts","documentation","events","exceptions","orchestration","security","testing","utilities","validation")

def test_official_reference_snapshot_has_269_unique_entries():
    data=json.loads((API_ROOT/"aws_official_service_inventory.json").read_text(encoding="utf-8"))
    names=[item["official_name"].casefold() for item in data["entries"]]
    assert data["official_reference_entry_count"]==269
    assert len(names)==269 and len(set(names))==269
    assert data["inventory_type"]=="AWS_GENERAL_REFERENCE_ENDPOINTS_AND_QUOTAS_SNAPSHOT"
    assert all(item["source"]=="AWS_GENERAL_REFERENCE" and item["live_connection_verified"] is False for item in data["entries"])

def test_official_source_registry_tracks_products_documentation_general_reference_iam_smithy_and_cloudformation():
    registry=json.loads((API_ROOT/"aws_official_source_registry.json").read_text(encoding="utf-8"))
    sources={item["id"]:item for item in registry["sources"]}
    required={"aws_products","aws_documentation","aws_general_reference","aws_service_authorization_reference","aws_api_models_smithy","aws_api_models_maven","aws_sdk_service_metadata","aws_cloudformation_resource_types","aws_cloudformation_specification"}
    assert required.issubset(sources)
    assert sources["aws_documentation"]["entry_count"]==203
    assert sources["aws_general_reference"]["entry_count"]==269
    assert sources["aws_api_models_smithy"]["status"]=="OFFICIAL_SOURCE_DISCOVERED_NOT_INGESTED"
    assert "Smithy" in sources["aws_api_models_smithy"]["title"]
    assert sources["aws_products"]["status"]=="DISCOVERED_NOT_FULLY_INGESTED"
    assert registry["portfolio_claim"]["exact_count_available"] is False

def test_official_smithy_api_model_snapshot_has_unique_service_ids_and_model_files():
    data=json.loads((API_ROOT/"aws_official_api_model_inventory.json").read_text(encoding="utf-8"))
    sdk_ids=[entry["sdk_id"] for entry in data["entries"]]
    assert data["service_model_directory_count"]==452
    assert data["model_json_file_count"]==452
    assert len(sdk_ids)==452 and len(set(sdk_ids))==452
    assert data["tree_truncated"] is False
    assert all(entry["source"]=="AWS_API_MODELS_SMITHY" and entry["model_path"].startswith("models/") for entry in data["entries"])

def test_api_root_manager_matches_all_sixteen_families():
    manager=get_api_manager()
    assert manager.status()["api_family_count"]==16
    assert manager.status()["live_connection_verified"] is False
    assert manager.list_families()["count"]==16
    assert manager.list_official_services()["count"]==269
    assert manager.status()["official_reference_entry_count"]==269
    assert manager.get_family("s3_storage")["folder"]=="aws_s3_storage_api_ecosystem"

def test_every_api_family_has_python_and_php_managers():
    for item in AWS_API_ECOSYSTEM["children"]:
        folder=API_ROOT/item["folder"]
        py=folder/"manager.py"; php=folder/"manager.php"
        assert py.is_file(),str(py); assert php.is_file(),str(php)
        compile(py.read_text(encoding="utf-8"),str(py),"exec")
        module=importlib.import_module("backend.api.global_ecosystem.global_api_ecosystem.aws_api_ecosystem."+item["folder"]+".manager")
        assert module.get_manager().status()["family_id"]==item["id"]

def test_core_family_python_php_manager_parity():
    for item in get_aws_core_catalog()["children"]:
        folder=ROOT/item["core_module"]
        assert (folder/"manager.py").is_file(),str(folder/"manager.py")
        assert (folder/"manager.php").is_file(),str(folder/"manager.php")
        compile((folder/"manager.py").read_text(encoding="utf-8"),str(folder/"manager.py"),"exec")

def test_all_eleven_shared_core_packages_have_python_php_managers():
    for name in SHARED:
        folder=CORE_ROOT/f"aws_shared_{name}_core_ecosystem"
        for ext in ("py","php"):
            path=folder/f"manager.{ext}"
            assert path.is_file(),str(path)
        compile((folder/"manager.py").read_text(encoding="utf-8"),str(folder/"manager.py"),"exec")

def test_core_and_api_root_managers_remain_metadata_only():
    core=get_core_manager(); api=get_api_manager()
    assert core.status()["success"] and core.health()["live_connections_verified"]==0
    assert api.status()["connected"] is False
