# Google Ecosystem — Global Continuous Integration

Canonical CI entry points live under `ci_google_ecosystem/ci_google_ecosystem/`.

The CI runner now uses the central Google test package:

- Python: `backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/`
- PHP: `backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/`

All 13 Google categories are represented in both languages: Core, API, Engine, Provider, Storage, Server, Cloud, Database, Config, Integration, DNS, Monitoring, and Model.

Run from the repository root:

```bash
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py all
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

Category test wrappers delegate to the existing Python/PHP category suites. The suites remain offline by default and do not claim live Google service connectivity.
