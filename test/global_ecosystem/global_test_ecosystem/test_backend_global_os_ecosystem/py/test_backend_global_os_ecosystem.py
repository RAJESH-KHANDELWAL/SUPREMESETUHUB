"""Repository-level Backend Global OS ecosystem tests."""
from pathlib import Path
from backend.os.global_ecosystem.global_os_ecosystem import get_manager

def test_global_os_contract():
 manager=get_manager(); assert manager.status()["ecosystem"]=="GLOBAL_OS_ECOSYSTEM"; assert manager.health()["healthy"] is True; assert manager.validate({"family":"Linux"})["family"]=="linux"
def test_repo_os_ci_files_exist():
 p=Path.cwd()/"continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_os_ecosystem/ci_backend_global_os_ecosystem"; assert (p/"ci_backend_global_os_ecosystem.py").is_file(); assert (p/"ci_backend_global_os_ecosystem.php").is_file()
