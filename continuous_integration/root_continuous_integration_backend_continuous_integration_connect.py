"""Root CI -> Backend CI connection (Python)."""
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]


def connect():
    target = ROOT / "backend/continuous_integration/ci_layer_connections.py"
    if not target.is_file():
        return {"name": "ROOT_TO_BACKEND_CI", "connected": False, "reason": "Backend CI entry point missing"}
    spec = importlib.util.spec_from_file_location("backend_ci_for_root", target)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    report = module.run()
    healthy = bool(report.get("healthy"))
    return {"name": "ROOT_TO_BACKEND_CI", "connected": healthy, "target": str(target.relative_to(ROOT)), "report": report}


if __name__ == "__main__":
    import json
    result = connect()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["connected"] else 1)
