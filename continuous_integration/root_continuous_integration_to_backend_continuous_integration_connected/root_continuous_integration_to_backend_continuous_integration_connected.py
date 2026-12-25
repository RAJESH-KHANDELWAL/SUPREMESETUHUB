"""Root CI -> Backend CI connection (Python)."""
from pathlib import Path
import importlib.util
import sys

ROOT = Path(__file__).resolve().parents[2]


def connect():
    target = ROOT / "backend/continuous_integration/continuous_integration.py"
    if not target.is_file():
        return {"name": "ROOT_TO_BACKEND_CI", "connected": False, "reason": "Backend CI entry point missing", "target": str(target)}
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    spec = importlib.util.spec_from_file_location("backend_ci_for_root", target)
    if spec is None or spec.loader is None:
        return {"name": "ROOT_TO_BACKEND_CI", "connected": False, "reason": "Backend CI module could not be loaded", "target": str(target)}
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
        report = module.run()
    except Exception as exc:
        return {"name": "ROOT_TO_BACKEND_CI", "connected": False, "reason": f"{type(exc).__name__}: {exc}", "target": str(target)}
    healthy = bool(report.get("healthy"))
    return {"name": "ROOT_TO_BACKEND_CI", "connected": healthy, "target": str(target.relative_to(ROOT)), "report": report}


if __name__ == "__main__":
    import json
    result = connect()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["connected"] else 1)
