"""Check the database Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_database_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("database", "backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/manager.py", "test_google_database_ecosystem.py")


if __name__ == "__main__":
    test_google_database_ecosystem()
