from pathlib import Path
from ..official_product_catalog import list_official_products
from ..catalog import list_github_families

ROOT = Path(__file__).resolve().parents[1]

def test_every_official_product_has_manager_php_python_and_service():
    for item in list_official_products():
        package = ROOT / f"github_{item['slug']}_core_ecosystem"
        for filename in ("__init__.py", "README.md", "manager.py", "manager.php", "service.py"):
            assert (package / filename).is_file(), (package, filename)

def test_product_managers_delegate_to_local_service():
    for item in list_official_products():
        package = ROOT / f"github_{item['slug']}_core_ecosystem"
        source = (package / "manager.py").read_text(encoding="utf-8")
        assert "from .service import" in source, package

def test_every_core_api_family_has_manager_php_python_and_service():
    for item in list_github_families():
        package = ROOT / f"github_{item['family']}_core_ecosystem"
        for filename in ("__init__.py", "README.md", "manager.py", "manager.php", "service.py"):
            assert (package / filename).is_file(), (package, filename)
        source = (package / "manager.py").read_text(encoding="utf-8")
        assert "from .service import" in source, package
