"""Frontend CI -> Backend CI CI connection (Python structural handshake)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def connect():
    required = {
        "target_ci_python": ROOT / "backend/continuous_integration/ci_layer_connections.py",
        "target_ci_php": ROOT / "backend/continuous_integration/ci_layer_connections.php",
        "frontend_ci_python": ROOT / "frontend/continuous_integration/ci_layer_connections.py",
        "frontend_ci_php": ROOT / "frontend/continuous_integration/ci_layer_connections.php",
    }
    checks = {key: path.is_file() for key, path in required.items()}
    healthy = all(checks.values())
    return {"name": "FRONTEND_TO_BACKEND_CI", "connected": healthy, "checks": checks}


if __name__ == "__main__":
    import json
    result = connect()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["connected"] else 1)
