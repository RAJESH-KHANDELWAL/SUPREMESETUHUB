# Google Core Product Package File Audit

**Audit date:** 2026-12-05  
**Branch audited:** `google-core-audit-20261205`  
**Scope:** All 109 entries in the checked-in Google Products Directory snapshot  
**Source inventory:** `backend/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json`  
**Method:** Rechecked each of the 109 expected package directories with GitHub Contents API on the audit branch. This is a file-presence and structure audit, not runtime validation.

## Verified results on the audit branch

| Check | Result |
|---|---:|
| Deduplicated official directory snapshot entries | 109 |
| Dedicated package directories present | 109/109 |
| Missing `README.md` | 0 |
| Missing `manager.py` | 0 |
| Missing `manager.php` | 0 |
| Missing `product_manifest.json` | 63 |
| Of those 63, with `ecosystem_manifest.json` | 48 |
| Of those 63, with `catalog_scope.json` | 15 |
| Packages without a directly visible test file or `tests/` directory | 44 |
| Packages with a directly visible test file or `tests/` directory | 65 |
| Existing package files overwritten by this audit | 0 |
| Runtime test suites executed during this audit | 0 |

## Interpretation and important corrections

- All 109 expected product folders exist on the audited branch.
- All 109 folders contain `README.md`, `manager.py`, and `manager.php`.
- The 63 packages without a root-level `product_manifest.json` are not automatically incomplete: 48 have the established `ecosystem_manifest.json` contract and 15 have `catalog_scope.json`. Do not add a second manifest or overwrite these contracts without checking manager imports and schema compatibility.
- The 15 packages using `catalog_scope.json` are:
  - `google_android_core_ecosystem`
  - `google_chrome_core_ecosystem`
  - `google_fitbit_core_ecosystem`
  - `google_fit_core_ecosystem`
  - `google_home_core_ecosystem`
  - `google_play_core_ecosystem`
  - `google_trends_core_ecosystem`
  - `google_tv_core_ecosystem`
  - `google_waze_core_ecosystem`
  - `google_youtube_kids_core_ecosystem`
  - `google_youtube_music_core_ecosystem`
  - `google_android_enterprise_core_ecosystem`
  - `google_chromeos_core_ecosystem`
  - `google_flutter_core_ecosystem`
  - `google_tensorflow_core_ecosystem`
- The 44 packages without a directly visible test file may still receive shared/provider-level coverage. Their actual test discovery and execution must be checked before classifying them as untested.
- The official directory snapshot has three overlapping filters: `For all` (76), `For business` (27), and `For developers` (19). The deduplicated union is 109. The existing unit test asserting 76 is for the `For all` catalogue function and is not inconsistent with the 109-entry deduplicated cross-filter inventory.
- Directory membership is not proof of product-specific research completeness, public API availability, entitlement, regional availability, or a live Google connection.

## Findings outside the 109-product baseline

The Core root also contains additional Google Cloud and technical packages. For example, AlloyDB, Bigtable, and Cloud TPU are present as separate packages but are not among the 109 entries in this specific Google Products Directory snapshot. They belong in a separately reconciled Google Cloud documentation catalogue audit; do not mix them into the 109 count.

## Validation status

- Folder and root-file presence was checked against the current audit branch, not `main`.
- No package files were changed during this file-presence audit.
- Runtime Python/PHP tests have not been executed in this audit.
- No CI success is claimed.

## Next work sequence

1. Inspect the 44 packages without directly visible tests and determine whether shared/provider-level tests cover their contracts.
2. Add focused package tests only where coverage is genuinely absent; avoid duplicate tests where shared coverage is sufficient.
3. Compare Python/PHP manager contracts and metadata schemas, including the `product_manifest.json`, `ecosystem_manifest.json`, and `catalog_scope.json` variants.
4. Execute the relevant Python and PHP test suites and record exact results.
5. Continue the separate official Google Cloud catalogue reconciliation, keeping product, API, service, documentation and feature counts distinct.
