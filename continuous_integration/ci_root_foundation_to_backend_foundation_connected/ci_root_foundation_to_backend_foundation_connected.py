"""Root Foundation to Backend Foundation connection check (continuous_integration)."""
from pathlib import Path

AREA = "continuous_integration"
CATEGORY = "continuous_integration"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "foundation/manager.py").is_file() and (parent / "backend/foundation/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with both Foundation managers was not found")

def connect():
    root = repository_root()
    paths = {
    "root_foundation_python": root / "foundation" / "manager.py",
    "root_foundation_php": root / "foundation" / "manager.php",
    "backend_foundation_python": root / "backend" / "foundation" / "manager.py",
    "backend_foundation_php": root / "backend" / "foundation" / "manager.php",
    "root_category": root / "continuous_integration",
    "backend_category": root / "backend/continuous_integration",
    }
    checks = {name: path.is_file() if name.endswith(("python", "php")) else path.is_dir() for name, path in paths.items()}
    return {"name": "ROOT_FOUNDATION_TO_BACKEND_FOUNDATION", "area": AREA, "category": CATEGORY, "direction": "root_to_backend", "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    import json
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
