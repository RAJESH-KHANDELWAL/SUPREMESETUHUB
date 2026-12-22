"""Backend OS domain tests."""
from backend.os import BackendOSEcosystemManager, get_manager
from pathlib import Path
def test_os_manager_contract():
 m=BackendOSEcosystemManager(); assert m.status()["status"]=="STRUCTURE_READY"; assert m.validate({"family":"Linux"})["family"]=="linux"; assert get_manager().status()["provider_neutral"] is True
def test_ci_entrypoints_exist():
 p=Path.cwd()/"backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_os_ecosystem/ci_backend_os_ecosystem"; assert (p/"ci_backend_os_ecosystem.py").is_file(); assert (p/"ci_backend_os_ecosystem.php").is_file()
