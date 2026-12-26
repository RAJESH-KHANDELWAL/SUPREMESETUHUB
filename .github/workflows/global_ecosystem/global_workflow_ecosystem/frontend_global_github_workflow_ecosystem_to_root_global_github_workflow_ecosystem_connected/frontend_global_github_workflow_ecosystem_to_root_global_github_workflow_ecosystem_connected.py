"""frontend global_github_workflow_ecosystem -> root global_github_workflow_ecosystem structural connection check."""
from pathlib import Path
import json


def find_repository_root():
    for candidate in Path(__file__).resolve().parents:
        if (candidate / ".github/workflows/global_ecosystem/global_github_workflow_ecosystem").is_dir() and (candidate / "frontend/.github/workflows/global_ecosystem/global_github_workflow_ecosystem").is_dir():
            return candidate
    raise RuntimeError("Repository root with root and frontend global_github_workflow_ecosystem directories was not found")


REPOSITORY_ROOT = find_repository_root()
DIRECTORIES = {
    "root": REPOSITORY_ROOT / ".github/workflows/global_ecosystem/global_github_workflow_ecosystem",
    "backend": REPOSITORY_ROOT / "frontend/.github/workflows/global_ecosystem/global_github_workflow_ecosystem",
    "frontend": REPOSITORY_ROOT / "frontend/.github/workflows/global_github_workflow_ecosystem",
}


def connect():
    source = DIRECTORIES["frontend"]
    target = DIRECTORIES["root"]
    checks = {
        "source_global_github_workflow_ecosystem_exists": source.is_dir(),
        "target_global_github_workflow_ecosystem_exists": target.is_dir(),
    }
    connected = all(checks.values())
    return {
        "name": "FRONTEND_GLOBAL_GITHUB_WORKFLOW_ECOSYSTEM_TO_ROOT_GLOBAL_GITHUB_WORKFLOW_ECOSYSTEM",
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
