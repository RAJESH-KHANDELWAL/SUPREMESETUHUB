# Google Ecosystem Tests

Language-specific regression tests are separated from CI runners:

- `py/`: pytest-based Python package, manager, registry and contract checks.
- `php/`: PHP CLI checks for the Google Ecosystem PHP entry points and syntax.

Run from the repository root:

```bash
python -m pytest -q backend/test/test_google_ecosystem/py
php backend/test/test_google_ecosystem/php/test_google_ecosystem_php.php
```

These are offline repository checks. They do not claim that Google accounts, credentials, or live Google services are connected.
