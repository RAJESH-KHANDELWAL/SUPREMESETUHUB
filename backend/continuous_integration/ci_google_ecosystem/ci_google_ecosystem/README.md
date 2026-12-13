# Google Ecosystem CI

This directory is the canonical Python/PHP orchestrator for the top-level Google Ecosystem and its eight dedicated ecosystem suites.

Run only the top-level Google Ecosystem Python tests:
```bash
python backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py google
```

Run only the PHP contract tests:
```bash
php backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php php
```

Run both top-level Google Ecosystem suites:
```bash
php backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php google
```

Run all eight Google ecosystem suites:
```bash
php backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

The top-level Python tests live in `backend/test/test_google_ecosystem/py/`; PHP contract tests live in `backend/test/test_google_ecosystem/php/`. Tests are offline by default and do not claim live Google account or API connectivity.
