# Google Engine CI

The root and backend CI runners are byte-identical:

- `continuous_integration/ci_google_engine_ecosystem/`
- `backend/continuous_integration/ci_google_engine_ecosystem/`

Run the combined offline regression and PHP syntax checks from the repository root:

```bash
php continuous_integration/ci_google_engine_ecosystem/ci_google_engine_ecosystem.php
php backend/continuous_integration/ci_google_engine_ecosystem/ci_google_engine_ecosystem.php
```

The Python runner checks the Google Engine root suite, the canonical Google Engine regression test, and both smoke-test files for each discovered Google Engine product package. The PHP runner validates PHP syntax in the Google Engine package.

GitHub Actions workflow: `.github/workflows/test-global-engine-ecosystem.yml`.

These tests validate local contracts and metadata only. They do not execute remote Google workloads or claim live Google connectivity.

 
## Google Provider ENGINE official-data contracts

The Python regression suite includes `google_provider_engine_ecosystem/test_provider_engine.py`. The PHP runner executes its PHP contract test and recursively lints the package. Only Google-owned official documentation/API references belong in the provider source register; repository, GitHub, CI, workflow, runner and system metadata are excluded.
