"""backend .github/workflows -> frontend .github/workflows structural connection check."""
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
WORKFLOW_DIRECTORIES = {
    "root": REPOSITORY_ROOT / ".github" / "workflows",
    "backend": REPOSITORY_ROOT / "backend" / ".github" / "workflows",
    "frontend": REPOSITORY_ROOT / "frontend" / ".github" / "workflows",
}


def connect():
    source = WORKFLOW_DIRECTORIES["backend"]
    target = WORKFLOW_DIRECTORIES["frontend"]
    checks = {
        "source_workflows_directory_exists": source.is_dir(),
        "target_workflows_directory_exists": target.is_dir(),
    }
    healthy = all(checks.values())
    return {
        "name": "BACKEND_GITHUB_WORKFLOWS_TO_FRONTEND_GITHUB_WORKFLOWS",
        "source": str(source.relative_to(REPOSITORY_ROOT)),
        "target": str(target.relative_to(REPOSITORY_ROOT)),
        "checks": checks,
        "connected": healthy,
        "status": "PASS" if healthy else "FAIL",
    }


if __name__ == "__main__":
    import json
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
