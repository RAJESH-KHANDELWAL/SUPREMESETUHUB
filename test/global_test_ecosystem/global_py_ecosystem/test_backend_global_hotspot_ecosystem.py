"""Repository-level structural and safety tests for Backend Global Hotspot."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "backend/hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem"
def test_hotspot_files_exist():
    assert (BASE / "README.md").is_file()
    assert (BASE / "manager.py").is_file()
    source = (BASE / "manager.py").read_text(encoding="utf-8")
    assert "configuration_applied" in source
    assert "Read-only preflight" in source
if __name__ == "__main__":
    test_hotspot_files_exist()
    print("Repository Backend Global Hotspot tests: PASS")
