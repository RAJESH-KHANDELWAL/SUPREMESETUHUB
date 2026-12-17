# Google Ecosystem Python Tests

This directory contains the focused Python regression suite for the top-level Google Ecosystem.

Run from the repository root:

```bash
python -m pytest -q --import-mode=importlib backend/test/test_google_ecosystem/py
python backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py google
```

The suite is offline by default. It validates repository contracts and must not claim live Google API connectivity.
