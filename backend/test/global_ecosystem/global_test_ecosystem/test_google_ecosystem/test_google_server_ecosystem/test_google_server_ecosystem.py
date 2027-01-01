"""Check the server Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_server_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("server", "backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/manager.py", "test_google_server_ecosystem.py")


if __name__ == "__main__":
    test_google_server_ecosystem()
