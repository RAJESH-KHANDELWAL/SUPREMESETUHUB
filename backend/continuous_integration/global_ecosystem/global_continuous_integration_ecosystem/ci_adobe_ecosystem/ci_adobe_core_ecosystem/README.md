# Adobe Core CI

The root and backend CI entry points are maintained as a mirrored pair. The root entry points delegate to the backend runners, so the test implementation has one canonical location.

## CI locations

- Root: `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/`
- Backend: `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/`

Both locations contain the Python and PHP entry points:

- `ci_adobe_core_ecosystem.py`
- `ci_adobe_core_ecosystem.php`

The root runners delegate to their backend counterparts. The backend runners execute the canonical Adobe Core test suites.

## Tests executed

Python CI runs:

- `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_core_ecosystem/test_adobe_core_ecosystem.py`
- `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/tests/test_unmapped_product_managers.py`

PHP CI runs:

- `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_core_ecosystem/test_adobe_core_ecosystem.php`
- `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/tests/test_unmapped_product_managers.php`

## Run locally

From the repository root:

```bash
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_core_ecosystem.py
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_core_ecosystem.py

php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_core_ecosystem.php
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_core_ecosystem.php
```

## GitHub Actions

The mirrored workflow files are:

- `.github/workflows/global_ecosystem/global_workflow_ecosystem/workflow_adobe_ecosystem/workflow_adobe_core_ecosystem/workflow_adobe_core_ecosystem.yml`
- `backend/.github/workflows/global_ecosystem/global_workflow_ecosystem/workflow_adobe_ecosystem/workflow_adobe_core_ecosystem/workflow_adobe_core_ecosystem.yml`

Both workflow files run the backend Python and PHP CI entry points. The workflows are configured for relevant pushes, pull requests targeting `main`, and manual dispatch.

## Scope and limitations

These are offline regression and contract checks. They do not authenticate to Adobe, call Adobe production APIs, verify product entitlements, or prove live Adobe connectivity. A passing CI run confirms only the checks that were executed.
