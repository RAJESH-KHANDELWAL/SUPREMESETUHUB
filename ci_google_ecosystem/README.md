# Google Ecosystem CI

This directory provides the backend Python/PHP orchestrator for Google Ecosystem CI.

Run the top-level Python suite:
```bash
python backend/ci_google_ecosystem/ci_google_ecosystem.py google
```

Run the PHP contract suite:
```bash
php backend/ci_google_ecosystem/ci_google_ecosystem.php php
```

Run both top-level suites:
```bash
php backend/ci_google_ecosystem/ci_google_ecosystem.php google
```

Run all eight Google ecosystem suites:
```bash
php backend/ci_google_ecosystem/ci_google_ecosystem.php all
```

Python tests live in `backend/test/test_google_ecosystem/py/`; PHP tests live in `backend/test/test_google_ecosystem/php/`. The suites validate offline repository contracts and do not claim live Google account or API connectivity.
