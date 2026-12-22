from pathlib import Path


def find_repository_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "backend").is_dir() and (candidate / "frontend").is_dir():
            return candidate
    raise RuntimeError("Repository root not found")


def main() -> int:
    root = find_repository_root()
    source = root / "frontend/workflow/global_workflow_ecosystem"
    target = root / "backend/workflow/global_workflow_ecosystem"
    missing = [str(path.relative_to(root)) for path in (source, target) if not path.is_dir()]
    if missing:
        print("Global workflow ecosystem connection check failed; missing: " + ", ".join(missing))
        return 1
    print("Global workflow ecosystem connection exists: frontend -> backend")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
