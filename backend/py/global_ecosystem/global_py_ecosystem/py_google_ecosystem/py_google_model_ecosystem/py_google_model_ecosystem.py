"""Offline Google Model entry points."""

ROUTE = {
    "scope": "model",
    "source": "backend/model/global_ecosystem/global_model_ecosystem/google_model_ecosystem/models.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_model_ecosystem/test_google_model_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_model_ecosystem.yml"
}
