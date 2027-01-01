"""Check the storage Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_storage_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("storage", "backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/manager.py", "test_google_storage_ecosystem.py")


if __name__ == "__main__":
    test_google_storage_ecosystem()
