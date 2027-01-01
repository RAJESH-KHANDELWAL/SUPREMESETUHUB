"""Check the api Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_api_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("api", "backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/manager.py", "test_google_api_ecosystem.py")


if __name__ == "__main__":
    test_google_api_ecosystem()
