"""Backend CI: validate backend managers and its frontend integration contracts."""
from pathlib import Path
import importlib.util
ROOT = Path(__file__).resolve().parents[2]

def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def run():
    foundation = _load(ROOT/"backend/foundation/backend_foundation_frontend_foundation_connect.py", "backend_foundation_frontend")
    infrastructure = _load(ROOT/"backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.py", "backend_infrastructure_frontend")
    f = foundation.connect_foundations()
    i = infrastructure.connect_infrastructure()
    healthy = bool(f.get("connected")) and bool(i.get("connected"))
    return {"name":"BACKEND LAYER CONNECTION CI","status":"PASS" if healthy else "FAIL",
            "foundation":f,"infrastructure":i,"healthy":healthy}

if __name__ == "__main__":
    import json
    result=run(); print(json.dumps(result,indent=2)); raise SystemExit(0 if result["healthy"] else 1)
