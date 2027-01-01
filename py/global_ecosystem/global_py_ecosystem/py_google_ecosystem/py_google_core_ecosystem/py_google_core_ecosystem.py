"""Offline Google Core entry points."""

ROUTE = {
    "scope": "core",
    "source": "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/manager.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_core_ecosystem/test_google_core_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_core_ecosystem.yml"
}
