"""Backend Foundation manager with six directional connection checks."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
FOUNDATION = ROOT / "backend/foundation"
CONNECTIONS = [
    "backend_foundation_to_root_foundation_connected",
    "root_foundation_to_backend_foundation_connected",
    "backend_foundation_to_frontend_foundation_connected",
    "frontend_foundation_to_backend_foundation_connected",
    "frontend_foundation_to_root_foundation_connected",
    "root_foundation_to_frontend_foundation_connected",
]


class BackendFoundationManager:
    NAME = "BACKEND FOUNDATION"
    VERSION = "1.6.0"

    def initialize(self):
        return self.health()

    def health(self):
        contract_path = FOUNDATION / "architecture_contract.json"
        try:
            contract = json.loads(contract_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            contract = {}

        work_modes_policy = contract.get("work_modes_and_client_boundaries_policy", {})
        adult_policy = contract.get("adult_personal_freedom_and_workplace_policy", {})
        work_policy = contract.get("work_assignment_policy", {})
        assignment_rules = work_policy.get("assignment_rules", [])
        execution_expectations = work_policy.get("execution_expectations", [])
        checks = {
            "foundation_package": (FOUNDATION / "__init__.py").is_file(),
            "foundation_manager_python": (FOUNDATION / "manager.py").is_file(),
            "foundation_manager_php": (FOUNDATION / "manager.php").is_file(),
            "architecture_contract": contract_path.is_file(),
            "architecture_contract_valid": contract.get("layer") == "backend",
            "work_modes_and_client_boundaries_policy_valid": (
                isinstance(work_modes_policy, dict)
                and all(bool(work_modes_policy.get(key)) for key in (
                    "principle", "engagement_modes", "family_and_team_work",
                    "client_customer_boundaries", "adult_only_services",
                    "prohibited_conduct", "choice_and_safety", "legal_compliance"
                ))
                and isinstance(work_modes_policy.get("engagement_modes"), list)
                and bool(work_modes_policy.get("engagement_modes"))
            ),
            "adult_personal_freedom_policy_valid": (
                isinstance(adult_policy, dict)
                and all(bool(adult_policy.get(key)) for key in (
                    "principle", "adult_only", "consent", "nudity_and_privacy",
                    "workplace_boundaries", "equality", "lawful_scope", "enforcement"
                ))
            ),
            "work_assignment_policy_valid": (
                isinstance(work_policy, dict)
                and bool(work_policy.get("principle"))
                and isinstance(assignment_rules, list)
                and bool(assignment_rules)
                and isinstance(execution_expectations, list)
                and bool(execution_expectations)
                and bool(work_policy.get("voluntary_support"))
            ),
            "global_ecosystem": (FOUNDATION / "global_ecosystem").is_dir(),
            "global_ecosystem_manager_python": (FOUNDATION / "global_ecosystem/manager.py").is_file(),
            "global_ecosystem_manager_php": (FOUNDATION / "global_ecosystem/manager.php").is_file(),
            "global_foundation_ecosystem_manager_python": (FOUNDATION / "global_ecosystem/global_foundation_ecosystem/manager.py").is_file(),
            "global_foundation_ecosystem_manager_php": (FOUNDATION / "global_ecosystem/global_foundation_ecosystem/manager.php").is_file(),
            "root_foundation_manager_python": (ROOT / "foundation/manager.py").is_file(),
            "root_foundation_manager_php": (ROOT / "foundation/manager.php").is_file(),
            "frontend_foundation_manager_python": (ROOT / "frontend/foundation/manager.py").is_file(),
            "frontend_foundation_manager_php": (ROOT / "frontend/foundation/manager.php").is_file(),
        }
        for folder in CONNECTIONS:
            path = FOUNDATION / folder
            checks[f"{folder}_folder"] = path.is_dir()
            checks[f"{folder}_python"] = (path / f"{folder}.py").is_file()
            checks[f"{folder}_php"] = (path / f"{folder}.php").is_file()

        healthy = all(checks.values())
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "READY" if healthy else "INCOMPLETE",
            "checks": checks,
            "healthy": healthy,
            "contract": contract,
        }

    def get_global_ecosystem_manager(self):
        from .global_ecosystem.manager import GlobalEcosystemManager
        return GlobalEcosystemManager()

    def shutdown(self):
        return {"name": self.NAME, "status": "STOPPED"}


def get_manager():
    return BackendFoundationManager()
