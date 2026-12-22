"""Frontend CI -> Root CI connection (Python), without recursive CI invocation."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def connect():
    required = {
        "root_ci_python": ROOT / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_repository_architecture/ci_repository_architecture.py",
        "root_ci_php": ROOT / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_repository_architecture/ci_repository_architecture.php",
        "root_foundation_python": ROOT / "foundation/manager.py",
        "root_foundation_php": ROOT / "foundation/manager.php",
        "root_infrastructure_python": ROOT / "infrastructure/manager.py",
        "root_infrastructure_php": ROOT / "infrastructure/manager.php",
    }
    checks = {name: path.is_file() for name, path in required.items()}
    healthy = all(checks.values())
    return {"name": "FRONTEND_TO_ROOT_CI", "connected": healthy, "checks": checks}


if __name__ == "__main__":
    import json
    result = connect()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["connected"] else 1)
