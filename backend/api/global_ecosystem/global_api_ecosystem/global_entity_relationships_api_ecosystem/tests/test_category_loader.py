from ..category_loader import inspect_category_packages

def test_all_api_category_packages_are_discoverable():
    result = inspect_category_packages()
    assert result["success"] is True
    assert result["count"] == 36
    assert not result["missing_files"]
