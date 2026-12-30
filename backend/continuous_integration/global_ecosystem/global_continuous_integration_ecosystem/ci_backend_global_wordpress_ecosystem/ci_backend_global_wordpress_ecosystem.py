"""WORDPRESS ecosystem Python CI entry point."""
from pathlib import Path
import subprocess
import sys

root = Path.cwd()
suite = root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_wordpress_ecosystem"
if not suite.is_dir():
    raise SystemExit(f"Python test suite missing: {suite}")
status = subprocess.call([sys.executable, "-m", "pytest", "-q", str(suite / "test_backend_global_wordpress_ecosystem.py")], cwd=root)
if status != 0:
    raise SystemExit(status)
subprocess.run([sys.executable, "backend/wordpress/global_ecosystem/global_wordpress_ecosystem/deployment/global_ecosystem/global_deployment_ecosystem/wordpress_deployment.py", "--repo-root", str(root)], cwd=root, check=True, stdout=subprocess.DEVNULL)

