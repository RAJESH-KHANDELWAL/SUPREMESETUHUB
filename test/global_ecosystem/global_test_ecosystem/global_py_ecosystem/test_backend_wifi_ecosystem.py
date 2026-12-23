"""Structural checks for repository-level Backend WiFi CI."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
CI = ROOT / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_wifi_ecosystem"
WORKFLOW = ROOT / "workflow/global_ecosystem/global_workflow_ecosystem/workflow_wifi_ecosystem/workflow_backend_wifi_ecosystem.yml"

def test_repository_wifi_ci_layout() -> None:
    required = [CI / "README.md", CI / "ci_backend_wifi_ecosystem.py", CI / "ci_backend_wifi_ecosystem.php", WORKFLOW]
    missing = [str(p.relative_to(ROOT)) for p in required if not p.is_file()]
    assert not missing, "Missing repository WiFi CI files: " + ", ".join(missing)

if __name__ == "__main__":
    test_repository_wifi_ci_layout()
    print("Repository WiFi CI layout: PASS")
