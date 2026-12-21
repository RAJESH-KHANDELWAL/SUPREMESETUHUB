from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[4]
REQUIRED = ["hotspot/global_ecosystem/global_hotspot_ecosystem/README.md","continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_hotspot_ecosystem/README.md","continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_hotspot_ecosystem/ci_backend_global_hotspot_ecosystem.py","continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_hotspot_ecosystem/ci_backend_global_hotspot_ecosystem.php","workflow/global_ecosystem/global_workflow_ecosystem/workflow_backend_global_hotspot_ecosystem/workflow_backend_global_hotspot_ecosystem.yml","test/global_test_ecosystem/global_py_ecosystem/test_backend_global_hotspot_ecosystem.py","test/global_test_ecosystem/global_php_ecosystem/test_backend_global_hotspot_ecosystem.php",".github/workflows/workflow_backend_global_hotspot_ecosystem.yml"]
missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
if missing:
    print("Missing Backend Global Hotspot CI/Workflow/Test files:", *missing, sep="\\n- ", file=sys.stderr)
    raise SystemExit(1)
print("Backend Global Hotspot structural check: PASS")
