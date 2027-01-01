"""Offline Google Integration entry points."""

ROUTE = {
    "scope": "integration",
    "source": "backend/integration/global_ecosystem/global_integration_ecosystem/google_integration_ecosystem/service.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_integration_ecosystem/test_google_integration_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_integration_ecosystem.yml"
}
