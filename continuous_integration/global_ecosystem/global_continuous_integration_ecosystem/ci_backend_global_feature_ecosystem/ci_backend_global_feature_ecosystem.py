"""CI entry point for Backend Global Feature Ecosystem."""
from pathlib import Path
import subprocess
import sys


def repository_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "backend/global_ecosystem/global_feature_ecosystem").is_dir():
            return candidate
    raise RuntimeError("Backend Global Feature Ecosystem module not found")


def main() -> int:
    module = repository_root() / "backend/global_ecosystem/global_feature_ecosystem"
    required = ("README.md", "__init__.py", "models.py", "registry.py", "service.py")
    missing = [name for name in required if not (module / name).is_file()]
    if missing:
        print("Missing feature module files: " + ", ".join(missing), file=sys.stderr)
        return 1
    result = subprocess.run([sys.executable, "-m", "compileall", "-q", str(module)], check=False)
    if result.returncode:
        return result.returncode
    print("Backend Global Feature Ecosystem CI passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
