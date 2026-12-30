#!/usr/bin/env python3
"""Backend authentication CI entrypoint; delegate to the canonical global CI."""
from pathlib import Path
import subprocess
import sys


def main() -> int:
    target = Path(__file__).resolve().parent.parent / "ci_backend_global_authentication_ecosystem" / "ci_backend_global_authentication_ecosystem.py"
    if not target.is_file():
        print("Global authentication CI not found", file=sys.stderr)
        return 2
    return subprocess.run([sys.executable, str(target)]).returncode


if __name__ == "__main__":
    raise SystemExit(main())
