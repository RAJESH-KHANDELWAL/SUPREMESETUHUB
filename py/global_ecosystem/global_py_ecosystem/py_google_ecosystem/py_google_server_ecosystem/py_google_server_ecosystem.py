"""Offline Google Server entry points."""

ROUTE = {
    "scope": "server",
    "source": "backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/manager.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_server_ecosystem/test_google_server_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_server_ecosystem.yml"
}
