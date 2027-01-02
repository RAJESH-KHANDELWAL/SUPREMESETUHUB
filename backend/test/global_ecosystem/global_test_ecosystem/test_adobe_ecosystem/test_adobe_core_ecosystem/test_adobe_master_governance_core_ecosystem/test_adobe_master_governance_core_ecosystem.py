"""Offline checks for Adobe master_governance_core."""

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[2] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "master_governance_core", *sys.argv[1:]]))

from pathlib import Path
import yaml


def test_master_routes_all_suites():
    root = Path(__file__).resolve().parents[7]
    index = yaml.safe_load((root / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.yml").read_text())
    workflow = yaml.safe_load((root / ".github/workflows/workflow_adobe_master_governance_core_ecosystem.yml").read_text())
    job = workflow["jobs"]["adobe-ecosystem"]
    assert job["uses"] == "./" + index["executable_workflow"]
    assert job["with"]["suite"] == "all"
    assert len(index["components"]) == 15
