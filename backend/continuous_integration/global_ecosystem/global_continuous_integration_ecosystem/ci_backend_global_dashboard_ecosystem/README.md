# CI Global Dashboard Ecosystem

- Repository entry point: `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_dashboard_ecosystem/`
- Canonical backend runner: `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_dashboard_ecosystem/`
- Python runner: `ci_backend_global_dashboard_ecosystem.py`
- PHP runner: `ci_backend_global_dashboard_ecosystem.php`
- Python suite: `backend/test/global_ecosystem/global_test_ecosystem/test_dashboard_ecosystem/py/test_global_dashboard_ecosystem.py`
- PHP suite: `backend/test/global_ecosystem/global_test_ecosystem/test_dashboard_ecosystem/php/test_global_dashboard_ecosystem.php`

The repository-level entry points delegate to the backend runner. This CI validates the current architecture contract; it does not claim live data connectors or production readiness.
