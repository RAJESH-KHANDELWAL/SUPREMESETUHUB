# Google Core CI

The root and backend copies are byte-identical:

- `continuous_integration/ci_google_core_ecosystem/`
- `backend/continuous_integration/ci_google_core_ecosystem/`

Run combined Python regression and PHP syntax checks from the repository root:

```bash
php continuous_integration/ci_google_core_ecosystem/ci_google_core_ecosystem.php
php backend/continuous_integration/ci_google_core_ecosystem/ci_google_core_ecosystem.php
```

The Python runner covers the Google Core domain/product checks, four-layer runtime contract, and the canonical Google Core regression test. The PHP runner validates PHP syntax in the Google Core package trees.

GitHub Actions workflow: `.github/workflows/google-core-domain-tests.yml`.

These offline checks do not call Google APIs or prove live connectivity. A passing syntax check is not a substitute for runtime integration tests.
