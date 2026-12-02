from . import __init__  # package marker for test discovery
from ..category_loader import inspect_category_packages

def test_all_core_category_packages_are_discoverable():
    result = inspect_category_packages()
    assert result["success"] is True
    assert result["count"] == 36
    assert not result["missing_files"]
