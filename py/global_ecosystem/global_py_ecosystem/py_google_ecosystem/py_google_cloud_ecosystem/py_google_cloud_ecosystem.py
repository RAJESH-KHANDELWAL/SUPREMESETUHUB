"""Offline Google Cloud entry points."""

ROUTE = {
    "scope": "cloud",
    "source": "backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/manager.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_cloud_ecosystem/test_google_cloud_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_cloud_ecosystem.yml"
}
