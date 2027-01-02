"""Collect only the backend test implementations during repository discovery."""

# These same-named root scripts are CLI delegates, not additional pytest suites.
collect_ignore_glob = ["test_adobe_*/test_adobe_*/test_adobe_*.py", "test_adobe_*.py", "test_adobe_*/test_adobe_*.py"]
