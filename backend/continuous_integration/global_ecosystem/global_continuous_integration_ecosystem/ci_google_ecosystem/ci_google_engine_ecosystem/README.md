# Google Engine CI

Run either command from the repository root with backend dependencies, pytest and PHP installed.

```bash
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_engine_ecosystem/ci_google_engine_ecosystem.php
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_engine_ecosystem/ci_google_engine_ecosystem.php
```

The root command delegates to the backend locally. In GitHub Actions the root step
checks the forwarding contract and the backend step runs the full suite once.

The suite checks all 147 Engine packages, their product-specific cases, both official
catalog views and Python/PHP inventory parity. It compares 129 product identities
with Core and API and tracks 18 supplemental namespaces separately. The PHP runner
also checks syntax and the PHP regression contract.

Workflow file: `.github/workflows/workflow_google_engine_ecosystem.yml`.

These offline tests neither authenticate to Google nor execute remote workloads.
