"""PHP global connection check: backend/php/global_ecosystem/global_php_ecosystem -> frontend/php/global_ecosystem/global_php_ecosystem."""
from pathlib import Path


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend").is_dir() and (parent / "frontend").is_dir():
            return parent
    raise RuntimeError("Repository root not found")


def check_connection() -> dict:
    root = repository_root()
    source = root / "backend/php/global_ecosystem/global_php_ecosystem"
    target = root / "frontend/php/global_ecosystem/global_php_ecosystem"
    missing = [
        str(path.relative_to(root))
        for path in (source, target)
        if not path.is_dir()
    ]
    return {
        "status": "PASS" if not missing else "FAIL",
        "source": "backend/php/global_ecosystem/global_php_ecosystem",
        "target": "frontend/php/global_ecosystem/global_php_ecosystem",
        "missing": missing,
    }


if __name__ == "__main__":
    result = check_connection()
    print(result)
    raise SystemExit(0 if result["status"] == "PASS" else 1)
