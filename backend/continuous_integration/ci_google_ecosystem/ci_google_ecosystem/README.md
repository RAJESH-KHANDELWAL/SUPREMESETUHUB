# Google Ecosystem CI

The Google Ecosystem test system has three explicit layers:

1. **Python CI** — focused pytest suites for CORE, API, ENGINE, STORAGE, SERVER, CLOUD and DATABASE, plus the dedicated Google Provider Python checks.
2. **PHP CI** — the six Google ecosystem PHP regression contracts, with syntax validation before execution.
3. **Main CI** — invokes the Python and PHP suites exactly once each and fails if either suite fails.

## Run the suites

From the repository root:

```bash
python backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py all
php backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem_php.php all
php backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

Run a focused ecosystem by replacing `all` with `core`, `api`, `engine`, `provider`, `storage`, `server`, `cloud` or `database`.

The root-level `continuous_integration/` entry points delegate to these canonical backend runners. The CI workflow runs Python and PHP in separate jobs, then runs a lightweight main integration/mirror-verification job after both pass.

Provider CI validates Google-owned official source provenance and Discovery API parser contracts. Storage CI remains a separate dedicated workflow for the Google Storage package, catalog, registry and offline storage contracts.

These checks validate repository code and offline contracts only. They do not claim live Google account, API credential, or cloud-service connectivity.
