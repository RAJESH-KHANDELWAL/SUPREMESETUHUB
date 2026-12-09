# Google Ecosystem CI

This directory provides a single entry point for offline regression checks across Google CORE, API, ENGINE, STORAGE, SERVER, CLOUD, and DATABASE.

## Run all seven
```bash
python backend/ci_google_ecosystem/ci_google_ecosystem.py all
php backend/ci_google_ecosystem/ci_google_ecosystem.php all
```

## Run one ecosystem
Replace `all` with `core`, `api`, `engine`, `storage`, `server`, `cloud`, or `database`.

The runner validates that each declared regression test exists before invoking pytest. It does not claim live Google account, API credential, or cloud-service connectivity.
