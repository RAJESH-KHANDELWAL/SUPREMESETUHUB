"""Run the backend foundation global database Python contract."""
from pathlib import Path
import subprocess
import sys

TEST = "backend/test/global_ecosystem/global_test_ecosystem/test_backend_foundation_global_database_ecosystem/test_backend_foundation_global_database_ecosystem.py"


def main() -> int:
    root = Path(__file__).resolve().parents[6]
    if not (root / TEST).is_file():
        print(f"Required test missing: {TEST}", file=sys.stderr)
        return 2
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", TEST], cwd=root, check=False
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
