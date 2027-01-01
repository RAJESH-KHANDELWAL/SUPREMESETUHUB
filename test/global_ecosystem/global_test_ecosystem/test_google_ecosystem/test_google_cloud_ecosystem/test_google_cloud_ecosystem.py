"""Check the cloud Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_cloud_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("cloud", "backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/manager.py", "test_google_cloud_ecosystem.py")


if __name__ == "__main__":
    test_google_cloud_ecosystem()
