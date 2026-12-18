# Google Ecosystem CI — Root Entry Points

This directory mirrors all eight dedicated Google Ecosystem CI entry points: CORE, API, ENGINE, PROVIDER, STORAGE, SERVER, CLOUD and DATABASE.

Run the top-level Google Ecosystem Python suite:
```bash
python continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py google
```

Run the top-level PHP contract suite:
```bash
php continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php php
```

Run both top-level Google Ecosystem suites:
```bash
php continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php google
```

Run all eight Google ecosystem suites:
```bash
php continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

The top-level Python tests live in `backend/test/test_google_ecosystem/py/`; PHP contract tests live in `backend/test/test_google_ecosystem/php/`. Root entry points delegate to the backend implementation. Validation is offline by default and does not imply live Google service connectivity.
