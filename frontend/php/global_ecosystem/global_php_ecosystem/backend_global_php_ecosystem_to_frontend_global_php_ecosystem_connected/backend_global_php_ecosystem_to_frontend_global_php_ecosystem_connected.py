#!/usr/bin/env python3
"""backend global php ecosystem to frontend global php ecosystem connected connection check."""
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
        "backend_global_php_ecosystem_directory": root / "backend/php/global_ecosystem/global_php_ecosystem",
        "frontend_global_php_ecosystem_directory": root / "frontend/php/global_ecosystem/global_php_ecosystem",
    }
    checks = {name: (path.is_dir() if name.endswith('_directory') else path.is_file()) for name, path in paths.items()}
    return {'name': 'BACKEND_GLOBAL_PHP_ECOSYSTEM_TO_FRONTEND_GLOBAL_PHP_ECOSYSTEM_CONNECTED', 'direction': 'backend_to_frontend', 'checks': checks, 'connected': all(checks.values())}
if __name__ == '__main__':
    result = check()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['connected'] else 1)
