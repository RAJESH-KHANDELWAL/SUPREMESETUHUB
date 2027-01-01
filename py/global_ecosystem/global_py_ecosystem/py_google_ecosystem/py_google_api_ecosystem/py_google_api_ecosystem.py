"""Offline Google API entry points."""

ROUTE = {
    "scope": "api",
    "source": "backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/manager.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_api_ecosystem/test_google_api_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_api_ecosystem.yml"
}
