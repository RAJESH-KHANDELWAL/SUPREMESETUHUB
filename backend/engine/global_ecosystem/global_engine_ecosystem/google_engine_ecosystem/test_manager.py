# Offline checks for the Google Engine provider manager and package inventory.
from copy import deepcopy
from datetime import date
import json
from pathlib import Path

from . import manager as manager_module
from .catalog import CHILD_ECOSYSTEMS
from .manager import GoogleEngineEcosystemManager
from .structure_audit import audit_structure

REQUIRED = (
    "README.md",
    "catalog_scope.json",
    "manager.py",
    "manager.php",
    "test_manager.py",
    "test.py",
)



def test_mapping_matrix_snapshot_date_is_valid_and_matches_declared_inventory():
    root = Path(__file__).resolve().parent
    matrix = json.loads(
        (root / "product_engine_mapping_matrix.json").read_text(encoding="utf-8")
    )
    date.fromisoformat(matrix["snapshot_date"])
    assert matrix["repository_package_count"] == len(matrix["packages"])
    assert len(matrix["packages"]) == len(CHILD_ECOSYSTEMS)

def test_engine_manager_discovers_all_google_product_packages():
    status = GoogleEngineEcosystemManager().status()
    assert status["layer"] == "ENGINE"
    assert status["product_ecosystem_count"] == len(CHILD_ECOSYSTEMS)
    assert status["live_connection_verified"] is False
    assert status["technical_mapping_verified_count"] == 2
    assert status["technical_mapping_pending_count"] == (
        status["product_index_count"] - status["technical_mapping_verified_count"]
    )
    assert status["repository_contract_only_count"] == 0
    assert status["technical_mapping_counts_reconcile"] is True
    assert status["live_connection_verified_count"] == 0
    assert status["remote_workloads_executed"] == 0


def test_repository_contract_only_mapping_is_counted_separately(monkeypatch):
    index = deepcopy(manager_module.load_index())
    index["product_ecosystems"][0]["technical_mapping_status"] = "REPOSITORY_CONTRACT_ONLY"
    index["product_ecosystems"][0]["live_connection_verified"] = False
    monkeypatch.setattr(manager_module, "load_index", lambda: index)

    status = GoogleEngineEcosystemManager().status()
    # Preserve the one existing official-evidence package while moving one
    # pending package into the repository-contract-only category.
    assert status["technical_mapping_verified_count"] == 1
    assert status["technical_mapping_pending_count"] == 145
    assert status["repository_contract_only_count"] == 1
    assert status["technical_mapping_status_counts"]["REPOSITORY_CONTRACT_ONLY"] == 1
    assert status["technical_mapping_counts_reconcile"] is True


def test_every_discovered_product_package_has_required_scaffold_files():
    root = Path(__file__).resolve().parent
    folders = [
        p for p in root.iterdir()
        if p.is_dir()
        and p.name.startswith("google_")
        and p.name.endswith("_engine_ecosystem")
    ]
    assert len(folders) == len(CHILD_ECOSYSTEMS)
    for folder in folders:
        for filename in REQUIRED:
            assert (folder / filename).is_file(), f"{folder.name} missing {filename}"


def test_root_structure_audit_checks_both_catalogues_and_identity_parity():
    report = audit_structure()
    assert report["status"] == "ok", report
    assert report["matrix_count_matches"] is True
    assert report["matrix_inventory_matches"] is True
    assert report["matrix_declared_count_matches"] is True
    assert report["matrix_missing_folders"] == []
    assert report["matrix_untracked_folders"] == []
    assert report["matrix_duplicate_packages"] == []
    assert report["index_inventory_matches"] is True
    assert report["index_missing_folders"] == []
    assert report["index_untracked_folders"] == []
    assert report["index_duplicate_folders"] == []
    assert report["index_identity_mismatches"] == []
    assert report["index_mapping_status_mismatches"] == []
    assert report["index_live_status_mismatches"] == []
    assert report["matrix_evidence_issues"] == []
    manager_status = GoogleEngineEcosystemManager().status()
    assert report["technical_mapping_verified_count"] == manager_status["technical_mapping_verified_count"]
    assert report["live_integration_verified_count"] == manager_status["live_connection_verified_count"]
    assert report["technical_mapping_status"] == (
        "VERIFIED" if report["technical_mapping_verified_count"] == report["folder_count"]
        else "PARTIAL" if report["technical_mapping_verified_count"]
        else "PENDING"
    )
    assert report["folder_count"] == len(CHILD_ECOSYSTEMS)


def test_python_and_php_provider_entry_points_exist():
    root = Path(__file__).resolve().parent
    assert (root / "manager.py").is_file()
    assert (root / "manager.php").is_file()
