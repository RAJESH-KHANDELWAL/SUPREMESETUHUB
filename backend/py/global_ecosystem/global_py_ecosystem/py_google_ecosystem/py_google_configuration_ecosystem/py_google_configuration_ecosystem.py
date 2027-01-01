"""Offline Google Configuration entry points."""

ROUTE = {
    "scope": "configuration",
    "source": "backend/config/global_ecosystem/global_config_ecosystem/google_config_ecosystem/manager.py",
    "check": "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_config_ecosystem/test_google_config_ecosystem.py",
    "workflow": ".github/workflows/workflow_google_configuration_ecosystem.yml"
}
