# Adobe API Continuous Integration

This directory contains the root-level Adobe API CI entry points.

- `ci_adobe_api_ecosystem.py` delegates to the canonical backend Python runner.
- `ci_adobe_api_ecosystem.php` delegates to the canonical backend PHP runner.
- The canonical tests live under `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/`.
- The root and backend CI entry points are verified by the Adobe API workflow.

Run from the repository root:

```bash
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_api_ecosystem/ci_adobe_api_ecosystem.py
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_api_ecosystem/ci_adobe_api_ecosystem.php
```

All API catalog entries remain explicitly partial until official endpoint discovery and account-entitlement verification are complete. Offline tests do not prove a live Adobe connection.
