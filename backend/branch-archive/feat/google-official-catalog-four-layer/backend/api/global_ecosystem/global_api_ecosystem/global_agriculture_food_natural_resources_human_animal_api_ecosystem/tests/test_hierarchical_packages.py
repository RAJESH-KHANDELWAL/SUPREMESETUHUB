"""Contract tests for first-class Agriculture API family packages."""
from pathlib import Path


def test_api_registry_contract():
    from ..hierarchical_api_registry import list_api_family_packages

    root = Path(__file__).resolve().parents[1]
    items = list_api_family_packages()
    assert len(items) == 83
    assert len({(item["provider_slug"], item["api_family_id"]) for item in items}) == 83
    for item in items:
        package = root / item["path"]
        assert (package / "README.md").is_file()
        assert (package / "manager.py").is_file()
        assert (package / "manager.php").is_file()
        assert (package / "service.py").is_file()
        assert (package / "__init__.py").is_file()
