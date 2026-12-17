# Google API CI

The root and backend copies are byte-identical:

- `continuous_integration/ci_google_api_ecosystem/`
- `backend/continuous_integration/ci_google_api_ecosystem/`

## Combined checks

```bash
php continuous_integration/ci_google_api_ecosystem/ci_google_api_ecosystem.php
php backend/continuous_integration/ci_google_api_ecosystem/ci_google_api_ecosystem.php
```

Each entry point runs provider and catalog regression tests, recursively checks PHP syntax under `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/`, and validates PHP/Python manager metadata parity.

The suite includes the Google API package tests and the canonical regression test at `backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem/test_google_api_ecosystem.py`. The Python runner also checks that the root and backend CI mirrors match.

GitHub Actions workflows:

- `.github/workflows/google-core-domain-tests.yml`
- `.github/workflows/google-api-ecosystem.yml`

These are offline structural checks. They do not authenticate with Google, make remote API requests, or prove live connectivity or project enablement. Preserve unverified API statuses until official documentation and live verification support a change.
