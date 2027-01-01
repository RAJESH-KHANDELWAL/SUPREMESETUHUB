"""Offline Google Storage entry points."""

ROUTE = {
    "scope": "storage",
    "source": "backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/manager.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_storage_ecosystem/test_google_storage_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_storage_ecosystem.yml"
}
