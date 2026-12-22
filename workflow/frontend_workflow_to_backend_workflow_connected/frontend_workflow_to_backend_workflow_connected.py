from pathlib import Path

def main():
    root = Path(__file__).resolve()
    while not ((root / "backend").is_dir() and (root / "frontend").is_dir()):
        if root.parent == root: raise RuntimeError("Repository root not found")
        root = root.parent
    missing = [name for name in ("frontend", "backend") if not (root / name).is_dir() and name != "root"]
    if missing:
        print("Missing workflow endpoint(s): " + ", ".join(missing)); return 1
    print("Workflow directory connection exists: frontend -> backend")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
