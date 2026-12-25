#!/usr/bin/env python3
"""php root foundation to backend foundation connected connection check."""
from pathlib import Path
import json
def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend").is_dir() and (parent / "frontend").is_dir():
            return parent
    raise RuntimeError("Repository root not found")
def check():
    root = repository_root()
    paths = {
        "root_category_directory": root / "foundation",
        "root_manager_py": root / "foundation/manager.py",
        "root_manager_php": root / "foundation/manager.php",
        "backend_category_directory": root / "backend/foundation",
        "backend_manager_py": root / "backend/foundation/manager.py",
        "backend_manager_php": root / "backend/foundation/manager.php",
    }
    checks = {name: (path.is_dir() if name.endswith('_directory') else path.is_file()) for name, path in paths.items()}
    return {'name': 'PHP_ROOT_FOUNDATION_TO_BACKEND_FOUNDATION_CONNECTED', 'direction': 'root_to_backend', 'checks': checks, 'connected': all(checks.values())}
if __name__ == '__main__':
    result = check()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['connected'] else 1)
