"""Check the configuration Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_configuration_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[1] / "test_google_ecosystem.py"))["check"]
    check("configuration", "backend/config/global_ecosystem/global_config_ecosystem/google_config_ecosystem/manager.py", "test_google_config_ecosystem.py")


if __name__ == "__main__":
    test_google_configuration_ecosystem()
