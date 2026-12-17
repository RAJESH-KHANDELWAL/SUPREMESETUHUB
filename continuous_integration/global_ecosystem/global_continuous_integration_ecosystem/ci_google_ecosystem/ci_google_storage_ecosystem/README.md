# Google Storage CI

## Canonical layout

- Canonical Python and PHP runners: `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem/`
- Repository-root compatibility entry points: `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem/`
- The root Python and PHP files intentionally delegate to the backend runners; they are wrappers and are not byte-identical copies.
- The README files in both locations must remain byte-identical.
- GitHub Actions invokes the root compatibility entry point, which delegates to the backend runner once.

## Local execution

```bash
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py
```

The combined PHP entry point runs the Python suite once, checks PHP syntax recursively in the Google Storage package, and executes the central PHP contract test.

## Coverage

Google Storage package manager, local JSON persistence, Cloud Storage adapter contract, runtime-store lifecycle, official catalog snapshot integrity, shared storage regression contracts, central Python/PHP tests, and root/backend CI entry-point validation.

## Scope

This is offline contract validation. It does not claim a live Google Drive or Google Cloud Storage connection, upload, download or synchronization.
