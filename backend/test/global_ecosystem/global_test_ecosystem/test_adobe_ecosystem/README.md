# Adobe Ecosystem Tests

This directory contains Adobe-provider test entry points. Adobe-owned product and implementation logic remains under `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/`; this directory contains test launchers and test documentation only.

## Core test layout

- `py/py_adobe_core_ecosystem/test_adobe_core_ecosystem.py` — Python entry point re-exporting the Adobe Core regression and official catalog tests.
- `php/php_adobe_core_ecosystem/test_adobe_core_ecosystem.php` — PHP entry point loading the Adobe Core PHP contract suite.

The canonical CI runners are maintained separately under:
- `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/`
- `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/`

The CI runners also execute the additional Core registry, catalog, and manager regression suites. Do not duplicate product implementation files in this test directory.

## Run the central entry points

From the repository root:

```bash
python -m pytest -q --import-mode=importlib backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_core_ecosystem/test_adobe_core_ecosystem.py
php backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_core_ecosystem/test_adobe_core_ecosystem.php
```
