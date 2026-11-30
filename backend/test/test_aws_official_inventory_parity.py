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
    assert data["inventory_type"]=="OFFICIAL_AWS_GENERAL_REFERENCE_SERVICE_ENDPOINTS_AND_QUOTAS"
    assert all(item["source"]=="AWS_GENERAL_REFERENCE" and item["live_connection_verified"] is False for item in data["entries"])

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
