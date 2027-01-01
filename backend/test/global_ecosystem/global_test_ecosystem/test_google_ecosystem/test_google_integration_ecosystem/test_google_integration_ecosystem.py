"""Check the integration Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_integration_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("integration", "backend/integration/global_ecosystem/global_integration_ecosystem/google_integration_ecosystem/service.py", "test_google_integration_ecosystem.py")


if __name__ == "__main__":
    test_google_integration_ecosystem()
