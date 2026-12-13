# Google Ecosystem CI — Root Entry Points

This directory provides root-level entry points for the canonical backend Google Ecosystem CI.

The test setup has three layers:
- **Google Ecosystem PY** — focused Python regression suites.
- **Google Ecosystem PHP** — PHP syntax and regression-contract tests.
- **Google Ecosystem Main CI** — runs both suites once each and reports one combined result.

Run from the repository root:

```bash
python continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py all
php continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem_php.php all
php continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

The root entry points delegate to the canonical implementation under `backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/`. Google Storage also retains its own separate dedicated CI workflow.

All checks are offline code and contract validation; they do not imply live Google service connectivity.
