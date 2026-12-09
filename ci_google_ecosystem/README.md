# Google Ecosystem CI — Repository Root Entry Point

This directory contains the repository-root entry points for the shared Google Ecosystem CI runner.

Run from the repository root:

```bash
python ci_google_ecosystem/ci_google_ecosystem.py all
php ci_google_ecosystem/ci_google_ecosystem.php all
```

Use `core`, `api`, `engine`, `storage`, `server`, `cloud`, or `database` instead of `all` to run one focused suite.

The canonical shared implementation is in `backend/ci_google_ecosystem/`.
