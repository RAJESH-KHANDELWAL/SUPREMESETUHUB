"""frontend .github/workflows -> backend .github/workflows structural connection check."""
from pathlib import Path
import json

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
DIRECTORIES = {
    "root": REPOSITORY_ROOT / ".github" / "workflows",
    "backend": REPOSITORY_ROOT / "backend" / ".github" / "workflows",
    "frontend": REPOSITORY_ROOT / "frontend" / ".github" / "workflows",
}


def connect():
    source = DIRECTORIES["frontend"]
    target = DIRECTORIES["backend"]
    checks = {
        "source_workflows_directory_exists": source.is_dir(),
        "target_workflows_directory_exists": target.is_dir(),
    }
    connected = all(checks.values())
    return {
        "name": "FRONTEND_GITHUB_WORKFLOWS_TO_BACKEND_GITHUB_WORKFLOWS",
        "source": str(source.relative_to(REPOSITORY_ROOT)),
        "target": str(target.relative_to(REPOSITORY_ROOT)),
        "checks": checks,
        "connected": connected,
        "status": "PASS" if connected else "FAIL",
    }


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
