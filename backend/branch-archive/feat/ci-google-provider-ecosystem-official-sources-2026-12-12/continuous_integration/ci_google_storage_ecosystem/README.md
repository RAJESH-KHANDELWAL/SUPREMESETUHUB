# Google Storage CI

Root and backend CI directories contain byte-identical runners:

- `continuous_integration/ci_google_storage_ecosystem/`
- `backend/continuous_integration/ci_google_storage_ecosystem/`

## Combined CI

Run from the repository root:

```bash
php continuous_integration/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php
php backend/continuous_integration/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php
```

Each PHP entry point runs the Python Google Storage regression suite, recursively validates PHP syntax in the Google Storage package, and executes the PHP manager contract test.

## Python tests

```bash
python continuous_integration/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py
python backend/continuous_integration/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py
```

The suite covers the Google Storage manager, local JSON persistence, safe namespace/key validation, official catalog snapshot storage, and SHA-256 integrity checks.

## Scope

This ecosystem currently uses the application-owned `LocalJSONStore`. CI verifies local storage behavior only. It does not claim a live Google Drive or Google Cloud Storage connection, upload, download, or synchronization.
