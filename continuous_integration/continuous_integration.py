"""Repository-level CI orchestrator for all six directional layer links.

Each directional connector is stored in its own same-named directory with
both Python and PHP implementations. Root-to-layer links execute target
layer CI; reverse and peer links perform non-recursive structural handshakes.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONNECTORS = (
    ("root_to_backend", "root_continuous_integration_to_backend_continuous_integration_connected/root_continuous_integration_to_backend_continuous_integration_connected.py", "connect"),
    ("backend_to_root", "backend_continuous_integration_to_root_continuous_integration_connected/backend_continuous_integration_to_root_continuous_integration_connected.py", "connect"),
    ("root_to_frontend", "root_continuous_integration_to_frontend_continuous_integration_connected/root_continuous_integration_to_frontend_continuous_integration_connected.py", "connect"),
    ("frontend_to_root", "frontend_continuous_integration_to_root_continuous_integration_connected/frontend_continuous_integration_to_root_continuous_integration_connected.py", "connect"),
    ("backend_to_frontend", "backend_continuous_integration_to_frontend_continuous_integration_connected/backend_continuous_integration_to_frontend_continuous_integration_connected.py", "connect"),
    ("frontend_to_backend", "frontend_continuous_integration_to_backend_continuous_integration_connected/frontend_continuous_integration_to_backend_continuous_integration_connected.py", "connect"),
)


def run():
    reports = {}
    for name, filename, function_name in CONNECTORS:
        path = Path(__file__).resolve().parent / filename
        if not path.is_file():
            reports[name] = {"connected": False, "reason": "Connector file missing"}
            continue
        spec = spec_from_file_location(f"repository_ci_{name}", path)
        if spec is None or spec.loader is None:
            reports[name] = {"connected": False, "reason": "Connector module could not be loaded"}
            continue
        module = module_from_spec(spec)
        try:
            spec.loader.exec_module(module)
            reports[name] = getattr(module, function_name)()
        except Exception as exc:
            reports[name] = {"connected": False, "reason": f"{type(exc).__name__}: {exc}"}
    checks = {name: bool(report.get("connected")) for name, report in reports.items()}
    healthy = all(checks.values())
    return {
        "name": "REPOSITORY CONTINUOUS INTEGRATION CONNECTIONS",
        "status": "PASS" if healthy else "FAIL",
        "checks": checks,
        "reports": reports,
        "healthy": healthy,
    }


if __name__ == "__main__":
    import json
    report = run()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["healthy"] else 1)
