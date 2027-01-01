"""Offline Google Engine entry points."""

ROUTE = {
    "scope": "engine",
    "source": "backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/manager.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_engine_ecosystem/test_google_engine_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_engine_ecosystem.yml"
}
