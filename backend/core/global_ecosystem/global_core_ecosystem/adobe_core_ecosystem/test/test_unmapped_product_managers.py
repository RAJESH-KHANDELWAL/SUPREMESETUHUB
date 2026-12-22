"""Contract tests for the 71 product-aware Adobe Core metadata managers."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ADOBE_CORE_PACKAGE_RECONCILIATION.json"

def test_all_71_product_folders_resolve_their_own_python_record():
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    entries = report["unmapped_scaffolds"]
    assert len(entries) == 71
    for entry in entries:
        package = ROOT / entry["package_directory"]
        manager_path = package / "manager.py"
        assert manager_path.is_file()
        spec = importlib.util.spec_from_file_location("adobe_" + entry["package_directory"], manager_path)
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        manager = module.get_manager()
        metadata = manager.get_metadata()
        readiness = manager.get_readiness()
        assert metadata["package_directory"] == entry["package_directory"]
        assert metadata["matched_official_name"] == entry["matched_official_name"]
        assert metadata["implementation"]["status"] == "METADATA_ADAPTER_ONLY"
        assert metadata["live_connection_verified"] is False
        assert readiness["status"] == "DISCOVERY_ONLY"
        assert readiness["integration_ready"] is False

def test_all_71_product_folders_have_php_managers():
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    for entry in report["unmapped_scaffolds"]:
        assert (ROOT / entry["package_directory"] / "manager.php").is_file()
