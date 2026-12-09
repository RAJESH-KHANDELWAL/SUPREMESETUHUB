# Google Ecosystem CI

This directory provides a single entry point for offline regression checks across Google CORE, API, ENGINE, STORAGE, SERVER, and CLOUD.

## Run all six
```bash
python backend/ci/google_ecosystem_ci.py all
php backend/ci/google_ecosystem_ci.php all
```

## Run one ecosystem
Replace `all` with `core`, `api`, `engine`, `storage`, `server`, or `cloud`.

The runner validates that each declared regression test exists before invoking pytest. It does not claim live Google account, API credential, or cloud-service connectivity.
