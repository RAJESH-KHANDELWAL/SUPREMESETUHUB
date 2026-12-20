"""Contract checks for the backend WiFi CI entry points."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
BASE = ROOT / "backend/continuous_integration/global_ecosystem/ci_wifi_ecosystem"
CANONICAL = ROOT / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_wifi_ecosystem"

def test_wifi_ci_contract() -> None:
    required = [
        BASE / "README.md",
        BASE / "ci_wifi_ecosystem.py",
        BASE / "ci_wifi_ecosystem.php",
        BASE / "workflow/workflow_wifi_ecosystem.yml",
        BASE / "test/py/test_wifi_ecosystem.py",
        BASE / "test/php/test_wifi_ecosystem.php",
        CANONICAL / "ci_wifi_ecosystem.py",
        CANONICAL / "ci_wifi_ecosystem.php",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    assert not missing, "Missing backend WiFi CI contract files: " + ", ".join(missing)

if __name__ == "__main__":
    test_wifi_ci_contract()
    print("Backend WiFi CI contract: PASS")
