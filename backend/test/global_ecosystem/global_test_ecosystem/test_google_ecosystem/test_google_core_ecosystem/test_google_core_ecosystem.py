"""Check the core Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_core_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("core", "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/manager.py", "test_google_core_ecosystem.py")


if __name__ == "__main__":
    test_google_core_ecosystem()
