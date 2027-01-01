"""Check the provider governance core Python route in this layer."""
from pathlib import Path
from runpy import run_path


def test_google_provider_governance_core_ecosystem() -> None:
    check = run_path(str(Path(__file__).resolve().parents[2] / "test_google_ecosystem.py"))["check"]
    check("provider_governance_core", "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/google_provider_governance_core_ecosystem/README.md", "ci_google_provider_governance_core_ecosystem.yml")


if __name__ == "__main__":
    test_google_provider_governance_core_ecosystem()
