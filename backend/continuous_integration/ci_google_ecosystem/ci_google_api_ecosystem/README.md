# Google API CI

The repository-level Google API entry point is located in the Global Continuous Integration Ecosystem:

`continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/`

The backend canonical runner is located at:

`backend/continuous_integration/ci_google_ecosystem/ci_google_api_ecosystem/`

## Run the checks

From the repository root:

```bash
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_api_ecosystem/ci_google_api_ecosystem.php
php backend/continuous_integration/ci_google_ecosystem/ci_google_api_ecosystem/ci_google_api_ecosystem.php
```

The repository-level Python and PHP files are compatibility entry points. They delegate to the backend canonical runners. The backend Python runner validates that the repository-level and backend CI mirror files are present and identical before running the offline Google API regression tests.

The suite checks the Google API package, official catalog and provider contracts, PHP syntax, and PHP/Python metadata parity. These checks do not authenticate with Google or establish live service connectivity.

GitHub Actions entry points:

- `.github/workflows/workflow_google_api_ecosystem.yml`
- `.github/workflows/workflow_google_ecosystem/workflow_google_api_ecosystem/workflow_google_api_ecosystem.yml`
- `.github/workflows/google-ecosystem-master.yml`
