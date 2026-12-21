"""Backend-level structural and read-only preflight tests."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "hotspot/global_ecosystem/global_hotspot_ecosystem/backend_hotspot_ecosystem"
def test_backend_hotspot_files_exist():
    assert (BASE / "README.md").is_file()
    assert (BASE / "manager.py").is_file()
if __name__ == "__main__":
    test_backend_hotspot_files_exist()
    print("Backend Hotspot tests: PASS")
