# Adobe Ecosystem Python Tests

This directory contains the central Python regression suite for the Adobe Ecosystem.

Run from the repository root:

```bash
python -m pytest -q --import-mode=importlib backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py
```

The suite reuses the implemented Adobe Core contract and official-catalog tests. It is offline by default and must not claim live Adobe API connectivity.
