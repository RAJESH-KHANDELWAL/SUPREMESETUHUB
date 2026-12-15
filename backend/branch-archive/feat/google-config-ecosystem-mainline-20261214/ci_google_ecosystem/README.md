# Google Ecosystem CI — Root Entry Points

Run the top-level Google Ecosystem Python suite:
```bash
python ci_google_ecosystem/ci_google_ecosystem.py google
```

Run the PHP contract suite:
```bash
php ci_google_ecosystem/ci_google_ecosystem.php php
```

Run both top-level suites:
```bash
php ci_google_ecosystem/ci_google_ecosystem.php google
```

Run all eight Google ecosystem suites:
```bash
php ci_google_ecosystem/ci_google_ecosystem.php all
```

The Python and PHP test sources are organized under `backend/test/test_google_ecosystem/py/` and `backend/test/test_google_ecosystem/php/`. Root entry points delegate to `backend/ci_google_ecosystem/`. Tests are offline by default and do not imply live Google service connectivity.
