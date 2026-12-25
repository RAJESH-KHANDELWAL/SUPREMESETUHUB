#!/usr/bin/env python3
"""php backend global infrastructure ecosystem to frontend global infrastructure ecosystem connected connection check."""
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
        "backend_category_directory": root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem",
        "backend_manager_py": root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py",
        "backend_manager_php": root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php",
        "frontend_category_directory": root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem",
        "frontend_manager_py": root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py",
        "frontend_manager_php": root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php",
    }
    checks = {name: (path.is_dir() if name.endswith('_directory') else path.is_file()) for name, path in paths.items()}
    return {'name': 'PHP_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED', 'direction': 'backend_to_frontend', 'checks': checks, 'connected': all(checks.values())}
if __name__ == '__main__':
    result = check()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['connected'] else 1)
