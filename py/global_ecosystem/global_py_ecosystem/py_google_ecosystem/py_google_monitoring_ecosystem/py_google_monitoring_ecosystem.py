"""Offline Google Monitoring entry points."""

ROUTE = {
    "scope": "monitoring",
    "source": "backend/monitoring/global_ecosystem/global_monitoring_ecosystem/google_monitoring_ecosystem/service.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_monitoring_ecosystem/test_google_monitoring_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_monitoring_ecosystem.yml"
}
