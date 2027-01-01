# Google Cloud CI

Root CI entry points delegate to the canonical backend runners; the README files must remain byte-identical:

- `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_cloud_ecosystem/`
- `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_cloud_ecosystem/`

Run from the repository root:

```bash
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_cloud_ecosystem/ci_google_cloud_ecosystem.php
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_cloud_ecosystem/ci_google_cloud_ecosystem.php
```

The runner checks the provider-level index, catalogue and structure tests, all category-level and product-record `test.py` files, and root wrapper delegation and README mirror parity. In GitHub Actions, the root PHP entry point checks the root contract and backend runner path; the separate backend step runs the full suite. The backend PHP entry point additionally lints all PHP files in both CLOUD package roots.

The indexed documentation-reference records are not a count of separately billed Google Cloud products. These checks validate local catalogue structure and code only; they do not authenticate to Google Cloud, provision resources, or prove live connectivity.
