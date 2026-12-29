"""WORDPRESS ecosystem Python CI entry point."""
from pathlib import Path
import subprocess
import sys

root = Path.cwd()
suite = root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_wordpress_ecosystem"
if not suite.is_dir():
    raise SystemExit(f"Python test suite missing: {suite}")
raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", "-q", str(suite / "test_backend_global_wordpress_ecosystem.py")], cwd=root))
