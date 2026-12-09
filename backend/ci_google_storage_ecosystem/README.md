# GOOGLE STORAGE CI

This backend CI entry point is mirrored byte-for-byte in the repository-root `ci_google_storage_ecosystem/` folder.

Run from the repository root:

```bash
php backend/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php
```

The runner validates mirror parity, runs the root manager regression test, required taxonomy/foundation tests and all discovered tests under the package `tests/` folder, executes the PHP contract test, and recursively lints package PHP files.

These are offline repository and local-adapter checks. They do not prove Google Drive or Google Cloud Storage live connectivity.
