"""Offline Google Database entry points."""

ROUTE = {
    "scope": "database",
    "source": "backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/manager.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_database_ecosystem/test_google_database_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_database_ecosystem.yml"
}
