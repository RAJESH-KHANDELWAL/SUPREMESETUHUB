"""Run the selected infrastructure domain contract from any directory."""
from pathlib import Path
import os
import subprocess
import sys

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Expected one infrastructure domain")
    root = Path(__file__).resolve().parents[5]
    test = root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_infrastructure_ecosystem/test_backend_global_infrastructure_domain.py"
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", str(test)], cwd=root,
        env={**os.environ, "INFRASTRUCTURE_TEST_DOMAIN": sys.argv[1]},
    )
    raise SystemExit(result.returncode)
