# Google Storage CI

## Canonical layout

- Canonical runner: `continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/`
- Backend mirror: `backend/continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/`
- Python, PHP and README files in both folders must remain byte-identical.
- GitHub Actions executes the canonical root runner once. The backend mirror is checked for parity and is not executed a second time.

## Local execution

```bash
php continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php
python continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py
```

The combined PHP entry point runs the Python suite once, checks PHP syntax recursively in the Google Storage package, and executes the central PHP contract test.

## Coverage

Google Storage package manager, local JSON persistence, Cloud Storage adapter contract, runtime-store lifecycle, official catalog snapshot integrity, shared storage regression contracts, central Python/PHP tests, and root/backend CI mirror parity.

## Scope

This is offline contract validation. It does not claim a live Google Drive or Google Cloud Storage connection, upload, download or synchronization.

 
## Google Provider STORAGE official-data contracts

The canonical Python regression suite includes the Google Provider STORAGE official-source contract. The combined PHP runner executes its PHP contract test and recursively lints the provider manager. The provider data register is restricted to Google-owned official storage documentation/API references; GitHub, CI, runner, workflow and local-system metadata are not provider data.
