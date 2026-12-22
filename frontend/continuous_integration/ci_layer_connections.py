"""Frontend CI: validate frontend managers and backend integration contracts."""
from pathlib import Path
import importlib.util
ROOT = Path(__file__).resolve().parents[2]

def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def run():
    foundation = _load(ROOT/"frontend/foundation/frontend_foundation_backend_foundation_connect.py", "frontend_foundation_backend")
    infrastructure = _load(ROOT/"frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.py", "frontend_infrastructure_backend")
    f = foundation.connect_foundations()
    i = infrastructure.connect_infrastructure()
    healthy = bool(f.get("connected")) and bool(i.get("connected"))
    return {"name":"FRONTEND LAYER CONNECTION CI","status":"PASS" if healthy else "FAIL",
            "foundation":f,"infrastructure":i,"healthy":healthy}

if __name__ == "__main__":
    import json
    result=run(); print(json.dumps(result,indent=2)); raise SystemExit(0 if result["healthy"] else 1)
