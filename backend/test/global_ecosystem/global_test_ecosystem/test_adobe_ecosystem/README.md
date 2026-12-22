# Adobe Ecosystem Tests

This directory contains the central Python and PHP test entry points for the Adobe ecosystem layers. Product implementation remains in its canonical API, CORE, DATABASE, ENGINE, and STORAGE roots; this directory contains test launchers and test documentation.

## Layer coverage

- **API:** Adobe API family contracts, official-reference metadata, shared HTTPS transport, pagination/retry behavior, OAuth Server-to-Server token-provider behavior with mocked responses, and Python/PHP catalog parity.
- **CORE:** Adobe Core contracts and registry/catalog regression tests.
- **DATABASE:** Structural and contract checks; these do not claim a live database connection.
- **ENGINE:** Structural and contract checks; these do not claim production execution.
- **STORAGE:** Structural and contract checks; these do not claim a live storage-provider connection.

The central runners discover and execute the implemented test suites:

- Python: `py/py_adobe_ecosystem.py`
- PHP: `php/php_adobe_ecosystem.php`

The Adobe API-specific tests are located at:

- `py/py_adobe_api_ecosystem/test_adobe_api_ecosystem.py`
- `php/php_adobe_api_ecosystem/test_adobe_api_ecosystem.php`

The canonical CI runners are maintained separately under:

- `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/`
- `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/`

## Run the central entry points

From the repository root:

```bash
python backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_ecosystem.py
php backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_ecosystem.php
```

## Verification boundary

A passing offline contract test proves repository-level contract behavior only. It does not prove Adobe account entitlements, product-profile permissions, real OAuth token issuance, live API connectivity, or production readiness. Never place Adobe client secrets or access tokens in source code, chat, or logs.
