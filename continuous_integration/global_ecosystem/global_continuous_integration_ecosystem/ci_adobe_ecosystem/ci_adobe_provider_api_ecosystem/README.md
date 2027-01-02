# Adobe Provider Api CI

Validate the nine Adobe source records, documentation URLs and provider evidence limits.

From the repository root, run both commands.

```sh
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_provider_api_ecosystem/ci_adobe_provider_api_ecosystem.py
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_provider_api_ecosystem/ci_adobe_provider_api_ecosystem.php
```

Tests live under `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/test_adobe_provider_api_ecosystem/`. Passing the suite does not verify a live Adobe connection.
