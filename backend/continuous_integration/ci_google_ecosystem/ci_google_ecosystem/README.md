# Google Ecosystem CI

This directory contains the canonical Python/PHP orchestrator and eight dedicated CI folders: CORE, API, ENGINE, PROVIDER, STORAGE, SERVER, CLOUD and DATABASE.

Run all eight:
```bash
python backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py all
php backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

Run one focused suite by replacing `all` with `core`, `api`, `engine`, `provider`, `storage`, `server`, `cloud` or `database`.

Each child folder has its own Python runner, PHP entry point and README. Provider CI validates Google-owned official source provenance and Discovery API parser contracts. Storage CI runs its dedicated catalog, registry, PHP and offline contract checks. Other ecosystem runners delegate to the shared focused regression suite.

These checks validate repository code and offline contracts; they do not claim live Google account, API credential, or cloud-service connectivity.
