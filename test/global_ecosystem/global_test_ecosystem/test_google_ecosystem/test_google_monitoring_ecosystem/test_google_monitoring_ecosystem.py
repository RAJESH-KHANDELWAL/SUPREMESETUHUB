"""Check the monitoring Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_monitoring_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("monitoring", "backend/monitoring/global_ecosystem/global_monitoring_ecosystem/google_monitoring_ecosystem/service.py", "test_google_monitoring_ecosystem.py")


if __name__ == "__main__":
    test_google_monitoring_ecosystem()
