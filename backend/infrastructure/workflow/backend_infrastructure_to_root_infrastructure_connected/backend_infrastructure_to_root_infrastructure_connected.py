"""Structural validator for the Root and Backend Infrastructure layers."""
from pathlib import Path
import json
file = Path(__file__).resolve()
root = next((p for p in (file.parent, *file.parents) if (p / "infrastructure").is_dir() and (p / "backend/infrastructure").is_dir()), None)
layer = file.parents[1].name
checks = {"repository_root_found": root is not None}
if root:
    checks.update({
        "root_manager_py": (root / "infrastructure/manager.py").is_file(),
        "root_manager_php": (root / "infrastructure/manager.php").is_file(),
        "backend_manager_py": (root / "backend/infrastructure/manager.py").is_file(),
        "backend_manager_php": (root / "backend/infrastructure/manager.php").is_file(),
        "root_layer_exists": (root / "infrastructure" / layer).is_dir(),
        "backend_layer_exists": (root / "backend/infrastructure" / layer).is_dir(),
    })
ok = all(checks.values())
print(json.dumps({"file": file.name, "layer": layer, "checks": checks, "ok": ok}, indent=2))
raise SystemExit(0 if ok else 1)
