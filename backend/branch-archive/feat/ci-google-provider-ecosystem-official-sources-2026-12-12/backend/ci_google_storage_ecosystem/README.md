# GOOGLE STORAGE CI

The Google Storage CI entry points are mirrored byte-for-byte in the repository root and backend CI folders.

Run either entry point from the repository root:

```bash
php ci_google_storage_ecosystem/ci_google_storage_ecosystem.php
php backend/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php
```

The runner executes the root manager regression suite, all required taxonomy/foundation tests, every discovered test module under the package `tests/` directory, PHP contract regression tests, and recursive PHP syntax validation.

These checks validate repository code and the application-owned local JSON adapter. They do not authenticate to Google or prove live Google Drive / Google Cloud Storage connectivity. Live provider tests must remain separately gated by authorized credentials and explicit integration-test configuration.
