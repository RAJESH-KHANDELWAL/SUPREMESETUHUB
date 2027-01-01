"""Offline Google Provider entry points."""

ROUTE = {
    "scope": "provider",
    "source": "backend/global_ecosystem/google_ecosystem/manager.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_provider_ecosystem/test_google_provider_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_provider_ecosystem.yml"
}
