# Google Ecosystem — Global Continuous Integration Entry Points

This directory is the canonical Google CI entry point inside the Global Continuous Integration Ecosystem.

Run the Python suite:
```bash
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py google
```

Run the PHP suite:
```bash
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php php
```

Run all suites:
```bash
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

The entry points delegate to the maintained backend runners in `backend/ci_google_ecosystem/`. Category-specific CI definitions remain organized in this directory. The suites are offline by default and do not imply live Google service connectivity.
