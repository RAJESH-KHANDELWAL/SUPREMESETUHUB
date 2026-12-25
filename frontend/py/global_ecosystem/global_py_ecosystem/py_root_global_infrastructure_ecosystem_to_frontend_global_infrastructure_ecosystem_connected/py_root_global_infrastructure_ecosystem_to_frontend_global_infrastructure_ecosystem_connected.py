#!/usr/bin/env python3
from pathlib import Path
import json
def check():
    root=next((p for p in Path(__file__).resolve().parents if (p/'backend').is_dir() and (p/'frontend').is_dir()),None)
    if root is None: raise RuntimeError('Repository root not found')
    checks={
        'root_directory':(root/'infrastructure/global_ecosystem/global_infrastructure_ecosystem').is_dir(),
        'frontend_directory':(root/'frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem').is_dir(),
    }
    return {'direction':'root_to_frontend','checks':checks,'connected':all(checks.values())}
if __name__=='__main__':
    result=check();print(json.dumps(result,indent=2));raise SystemExit(0 if result['connected'] else 1)
