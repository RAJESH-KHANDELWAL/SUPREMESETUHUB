# Adobe Core CI

Root and backend CI entry points are mirrored compatibility launchers. The backend runners are canonical; GitHub Actions invokes each backend runner once.

## CI directories

- Root: `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/`
- Backend: `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/`

Each directory contains `README.md`, `ci_adobe_core_ecosystem.py`, and `ci_adobe_core_ecosystem.php`. The README copies are maintained byte-for-byte identical.

## Python coverage

The backend Python runner executes:
- Central Adobe Core Python suite: `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_core_ecosystem/test_adobe_core_ecosystem.py`
- Core regression suite: `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/test_adobe_core_ecosystem.py`
- Product alias registry suite: `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/test_adobe_product_alias_registry.py`
- Official catalog suite: `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/test_official_adobe_catalogs.py`
- All Python tests in `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/tests/`

## PHP coverage

The backend PHP runner executes:
- Central Adobe Core PHP suite: `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_core_ecosystem/test_adobe_core_ecosystem.php`
- Core PHP regression suite: `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/test_adobe_core_ecosystem.php`
- Unmapped product manager PHP suite: `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/tests/test_unmapped_product_managers.php`

Both runners fail immediately if a required test target is missing or a test suite fails.

## Run locally

From the repository root:

```bash
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_core_ecosystem.py
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_core_ecosystem.py
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_core_ecosystem.php
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_core_ecosystem.php
```

## GitHub Actions

Root and backend workflow mirrors are located at:
- `.github/workflows/global_ecosystem/global_workflow_ecosystem/workflow_adobe_ecosystem/workflow_adobe_core_ecosystem/workflow_adobe_core_ecosystem.yml`
- `backend/.github/workflows/global_ecosystem/global_workflow_ecosystem/workflow_adobe_ecosystem/workflow_adobe_core_ecosystem/workflow_adobe_core_ecosystem.yml`

Both workflow files invoke the canonical backend Python and PHP runners for relevant pushes, pull requests targeting `main`, and manual dispatch.

## Scope

These are offline regression and contract checks. They do not authenticate to Adobe, call Adobe production APIs, verify product entitlements, or prove live Adobe connectivity. Passing CI proves only the checks actually executed.
