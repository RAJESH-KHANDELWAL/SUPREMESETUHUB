"""Audit required files in all Google SERVER product namespaces."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REQUIRED = ("README.md", "catalog_scope.json", "manager.py", "manager.php", "test_manager.py", "test.py")


def audit_structure():
    folders = sorted(
        p for p in ROOT.iterdir()
        if p.is_dir() and p.name.startswith("google_") and p.name.endswith("_server_ecosystem")
    )
    missing = {
        p.name: [name for name in REQUIRED if not (p / name).is_file()]
        for p in folders
    }
    missing = {key: value for key, value in missing.items() if value}
    return {
        "layer": "SERVER",
        "folder_count": len(folders),
        "required_files": list(REQUIRED),
        "missing": missing,
        "status": "ok" if folders and not missing else "incomplete",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_structure(), indent=2))
