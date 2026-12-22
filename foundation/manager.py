"""Repository-wide Foundation manager and layer ownership contract."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

class RepositoryFoundationManager:
    NAME = "REPOSITORY FOUNDATION"
    VERSION = "1.0.0"

    def health(self):
        contract = ROOT / "foundation" / "architecture_contract.json"
        data = {}
        try:
            data = json.loads(contract.read_text(encoding="utf-8"))
        except Exception as exc:
            data = {"error": str(exc)}
        checks = {
            "foundation_package": (ROOT / "foundation" / "__init__.py").is_file(),
            "foundation_manager_py": (ROOT / "foundation" / "manager.py").is_file(),
            "foundation_manager_php": (ROOT / "foundation" / "manager.php").is_file(),
            "architecture_contract": contract.is_file(),
            "backend_foundation_python": (ROOT / "backend/foundation/manager.py").is_file(),
            "backend_foundation_php": (ROOT / "backend/foundation/manager.php").is_file(),
            "frontend_foundation_python": (ROOT / "frontend/foundation/manager.py").is_file(),
            "frontend_foundation_php": (ROOT / "frontend/foundation/manager.php").is_file(),
            "repository_ci": (ROOT / "continuous_integration").is_dir(),
            "repository_workflow": (ROOT / "workflow").is_dir(),
            "repository_tests": (ROOT / "test").is_dir(),
        }
        checks["contract_has_three_layers"] = set(data.get("layers", {})) == {"repository", "backend", "frontend"}
        return {"name": self.NAME, "version": self.VERSION,
                "status": "READY" if all(checks.values()) else "INCOMPLETE",
                "checks": checks, "healthy": all(checks.values()), "contract": data}

def get_manager():
    return RepositoryFoundationManager()
