#!/usr/bin/env python3
from pathlib import Path
import json
def check():
    root=next((p for p in Path(__file__).resolve().parents if (p/'backend').is_dir() and (p/'frontend').is_dir()),None)
    if root is None: raise RuntimeError('Repository root not found')
    paths={
        "root_directory": root / "foundation/global_ecosystem/global_foundation_ecosystem",
        "root_manager_py": root / "foundation/global_ecosystem/global_foundation_ecosystem/manager.py",
        "root_manager_php": root / "foundation/global_ecosystem/global_foundation_ecosystem/manager.php",
        "frontend_directory": root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem",
        "frontend_manager_py": root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py",
        "frontend_manager_php": root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php",
    }
    checks={k:(v.is_dir() if k.endswith('_directory') else v.is_file()) for k,v in paths.items()}
    return {'direction':'root_to_frontend','checks':checks,'connected':all(checks.values())}
if __name__=='__main__':
    result=check();print(json.dumps(result,indent=2));raise SystemExit(0 if result['connected'] else 1)
