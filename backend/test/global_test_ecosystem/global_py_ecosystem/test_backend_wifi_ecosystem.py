"""Structural checks for backend-level Backend WiFi CI."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
CI = ROOT / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_wifi_ecosystem"
WORKFLOW = ROOT / "backend/workflow/global_ecosystem/global_workflow_ecosystem/workflow_wifi_ecosystem/workflow_backend_wifi_ecosystem.yml"

def test_backend_wifi_ci_layout() -> None:
    required = [CI / "README.md", CI / "ci_backend_wifi_ecosystem.py", CI / "ci_backend_wifi_ecosystem.php", WORKFLOW]
    missing = [str(p.relative_to(ROOT)) for p in required if not p.is_file()]
    assert not missing, "Missing backend WiFi CI files: " + ", ".join(missing)

if __name__ == "__main__":
    test_backend_wifi_ci_layout()
    print("Backend WiFi CI layout: PASS")
