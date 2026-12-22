# Google Ecosystem CI — Root Entry Points

This directory mirrors all eight dedicated Google Ecosystem CI entry points: CORE, API, ENGINE, PROVIDER, STORAGE, SERVER, CLOUD and DATABASE.

Run all eight from the repository root:
```bash
python continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py all
php continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

Each child directory contains its own Python runner, PHP entry point and README. Root entry points delegate to the canonical implementation under `backend/ci_google_ecosystem/`.

Validation covers local tests, source provenance, catalogs and offline contracts only; it does not imply live Google service connectivity.
