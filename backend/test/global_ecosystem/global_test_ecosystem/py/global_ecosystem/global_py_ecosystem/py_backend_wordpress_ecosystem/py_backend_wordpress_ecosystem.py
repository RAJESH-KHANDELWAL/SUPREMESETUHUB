"""Python suite launcher for WORDPRESS ALIAS ecosystem."""
from pathlib import Path
import subprocess
import sys
suite = Path.cwd() / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_wordpress_ecosystem" / "py"
raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", "-q", str(suite)]))
