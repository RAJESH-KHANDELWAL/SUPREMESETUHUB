"""Contract tests for first-class Agriculture CORE subdomain packages."""
from pathlib import Path


def test_core_registry_contract():
    from ..hierarchical_package_registry import list_subdomain_packages

    root = Path(__file__).resolve().parents[1]
    items = list_subdomain_packages()
    assert len(items) == 84
    assert len({(item["domain_id"], item["subdomain_id"]) for item in items}) == 84
    for item in items:
        package = root / item["path"]
        assert (package / "README.md").is_file()
        assert (package / "manager.py").is_file()
        assert (package / "manager.php").is_file()
        assert (package / "__init__.py").is_file()
