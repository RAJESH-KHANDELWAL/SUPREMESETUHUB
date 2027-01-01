# Google CI

The main runner is `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py`. Its PHP counterpart runs both languages with `all` and PHP alone with `php`. Run from the repository root with the backend dependencies installed.

```bash
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py layout
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py all
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php php
python backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/test_google_ecosystem.py
php backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/test_google_ecosystem.php
```

The CI index registers 13 categories. The two governance packages under Core check the policy links offline. They require Python with PyYAML, including when called through PHP. Both `configuration` and `config` select the original configuration tests. Older nested CI paths still forward to the main runner.

The Python and PHP registries describe the local implementation, tests and workflow for each category. These checks do not establish an authenticated Google connection.
