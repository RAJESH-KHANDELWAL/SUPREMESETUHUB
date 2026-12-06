# Google Core Product Package File Audit

**Audit date:** 2026-12-06 (structural inventory refreshed; CI update appended)  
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
| Missing `product_manifest.json` | 62 |
| Of those 62, with `ecosystem_manifest.json` as an alternative contract | 47 |
| Of those 62, relying on `catalog_scope.json` without `ecosystem_manifest.json` | 15 |
| Packages without a directly visible test file or `tests/` directory | 42 |
| Packages with a directly visible test file or `tests/` directory | 67 |
| Existing package files overwritten by this audit | 0 |
| Runtime test suites executed during this audit | 0 |

## Interpretation and important corrections

- All 109 expected product folders exist on the audited branch.
- All 109 folders contain `README.md`, `manager.py`, and `manager.php`.
- The 62 packages without a root-level `product_manifest.json` are not automatically incomplete: 47 have the established `ecosystem_manifest.json` contract and 15 rely on `catalog_scope.json` without an `ecosystem_manifest.json`. No duplicate manifests should be added without package-specific schema/import compatibility evidence. Do not add a second manifest or overwrite these contracts without checking manager imports and schema compatibility.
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
- The 43 packages without a directly visible test file may still receive shared/provider-level coverage. Their actual test discovery and execution must be checked before classifying them as untested.
- The official directory snapshot has three overlapping filters: `For all` (76), `For business` (27), and `For developers` (19). The deduplicated union is 109. The existing unit test asserting 76 is for the `For all` catalogue function and is not inconsistent with the 109-entry deduplicated cross-filter inventory.
- Directory membership is not proof of product-specific research completeness, public API availability, entitlement, regional availability, or a live Google connection.

## Packages without directly visible package-level tests

The original audit identified 43 packages without a directly visible test file or `tests/` directory. The subsequent Android Auto manager test added in this PR reduces the current count to 42. The remaining list is:

- `google_android_auto_core_ecosystem`
- `google_android_tv_core_ecosystem`
- `google_cars_with_google_built_in_core_ecosystem`
- `google_chromebook_and_chromeos_core_ecosystem`
- `google_digital_wellbeing_core_ecosystem`
- `google_files_core_ecosystem`
- `google_finance_core_ecosystem`
- `google_find_hub_core_ecosystem`
- `google_gboard_core_ecosystem`
- `google_arts_and_culture_core_ecosystem`
- `google_assistant_core_ecosystem`
- `google_beam_core_ecosystem`
- `google_googlebook_core_ecosystem`
- `google_cast_core_ecosystem`
- `google_fi_wireless_core_ecosystem`
- `google_messages_core_ecosystem`
- `google_play_pass_core_ecosystem`
- `google_play_protect_core_ecosystem`
- `google_tv_streamer_core_ecosystem`
- `google_lens_core_ecosystem`
- `google_gemini_notebook_core_ecosystem`
- `google_pixel_buds_core_ecosystem`
- `google_pixel_tablet_core_ecosystem`
- `google_pixel_watch_core_ecosystem`
- `google_scholar_core_ecosystem`
- `google_wear_os_by_google_core_ecosystem`
- `google_youtube_tv_core_ecosystem`
- `google_chrome_enterprise_core_ecosystem`
- `google_demand_gen_core_ecosystem`
- `google_marketing_platform_core_ecosystem`
- `google_local_services_ads_core_ecosystem`
- `google_manufacturer_center_core_ecosystem`
- `google_performance_max_core_ecosystem`
- `google_pixel_for_business_core_ecosystem`
- `google_search_ads_core_ecosystem`
- `google_shopping_ads_core_ecosystem`
- `google_youtube_ads_core_ecosystem`
- `google_ai_for_developers_core_ecosystem`
- `google_cloud_computing_core_ecosystem`
- `google_for_developers_core_ecosystem`
- `google_identity_platform_core_ecosystem`
- `google_interactive_media_ads_core_ecosystem`
- `google_web_core_ecosystem`

A missing package-local test is a coverage gap to investigate, not automatic proof that shared tests do not cover the package.

## Findings outside the 109-product baseline

The Core root also contains additional Google Cloud and technical packages. For example, AlloyDB, Bigtable, and Cloud TPU are present as separate packages but are not among the 109 entries in this specific Google Products Directory snapshot. They belong in a separately reconciled Google Cloud documentation catalogue audit; do not mix them into the 109 count.

## Validation status

- Folder and root-file presence was checked against the current audit branch, not `main`.
- No package files were changed during this file-presence audit.
- Runtime Python/PHP tests have not been executed in this audit.
- No CI success is claimed.

## Next work sequence

1. Inspect the 42 packages without directly visible tests and determine whether shared/provider-level tests cover their contracts.
2. Add focused package tests only where coverage is genuinely absent; avoid duplicate tests where shared coverage is sufficient.
3. Compare Python/PHP manager contracts and metadata schemas, including the `product_manifest.json`, `ecosystem_manifest.json`, and `catalog_scope.json` variants.
4. Execute the relevant Python and PHP test suites and record exact results.
5. Continue the separate official Google Cloud catalogue reconciliation, keeping product, API, service, documentation and feature counts distinct.

## Coverage improvement committed after the audit

- Added a shared contract test at `backend/test/test_google_core_ecosystem.py`.
- The test checks all 109 inventory entries for their exact package directory, `README.md`, Python manager, PHP manager, and at least one supported metadata contract (`product_manifest.json`, `ecosystem_manifest.json`, or `catalog_scope.json`). It also parses each present metadata JSON file.
- This shared test is intended to cover package structure for the 43 folders without package-local tests; it does not replace product-specific behavioral tests.
- The shared contract test has now been executed in the latest Google Core CI runs; see the 2026-12-06 validation update below.

## CI investigation — 2026-12-05

The active PR workflow run for commit `710e9204ea833db7635b10fbb6b2c0c5af328f93` exposed the following:

- Python syntax validation passed for the tracked Python files.
- The focused Google Core test step was skipped because the earlier full `backend/test` discovery step failed.
- The broad Python test discovery ran 248 tests and ended with 5 import errors. The common exception was:
  `ModuleNotFoundError: No module named 'backend.server.global_ecosystem.global_server_ecosystem.google_server'`.
- The import originates from `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/__init__.py`, which imports a sibling module that is absent from that directory's parent. This is a SERVER-layer package/import defect, not evidence of a missing Google Core product package.
- A separate Python Core Database workflow also failed during its central database service test step with the same missing Google Server module import in its test output. The unrelated database failure has not been modified as part of this Google Core package audit.

## CI sequencing correction

In commit `0939036d6f295f6b1d8108b94f5ac6524f98ae34`, the active `.github/workflows/test-global-ecosystem.yml` workflow was updated so the focused Google Core test step runs immediately after backend test dependencies are installed and **before** broad `backend/test` discovery. This prevents unrelated broad-suite import errors from skipping the dedicated Google Core tests.

The new workflow order has been committed. A successful run of that revised order has not yet been confirmed at the time this report was updated.



## CI validation update — 2026-12-05

- The official source registry contains 49 registered sources: 9 explicitly enabled for synchronization and 40 registered but disabled. The sync regression test was corrected to validate the explicit nine-source allowlist and to assert that Google API Discovery remains registered but disabled pending its source-specific snapshot/refresh workflow. No sources were enabled merely to satisfy a test count.
- GitHub Actions run [47527603130](https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB/actions/runs/47527603130) passed: 33 Python tests and PHP syntax validation of 345 files.
- GitHub Actions run [47527724192](https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB/actions/runs/47527724192) passed with both CI entry points executed independently: root runner and backend runner each completed the 33-test suite and 345-file PHP syntax scan. The workflow also verified byte-identical root/backend Python runners, PHP runners and READMEs, plus byte-identical YAML reference copies at `.github/workflow/` and `workflow/`.
- The runnable temporary GitHub Actions workflow remains at `.github/workflows/ci-google-core-ecosystem-temporary.yml`. The two reference YAML copies outside `.github/workflows/` are not automatically discovered by GitHub Actions.

## Remaining completeness work — not covered by the passing CI

- All 109 official directory-listed product packages have their expected folders and root README/Python manager/PHP manager files. This is structural coverage, not complete product research.
- The 109-entry directory index currently marks **all 109 detailed product profiles** as `pending_product_specific_official_source_verification`. These need evidence-backed product profiles; directory membership alone must not be presented as a complete profile.
- Of the 62 packages without root-level `product_manifest.json`, 47 use `ecosystem_manifest.json` as an alternative contract and 15 rely on `catalog_scope.json` without `ecosystem_manifest.json`. Preserve these established contracts unless a package-specific compatibility review proves a change is needed.
- 42 packages have no directly visible package-local test file or `tests/` directory. The shared 109-package contract test verifies structure and parses available metadata; it does not replace package-specific behavior tests.
- The Google API Discovery endpoint remains registered but disabled and unsnapshotted. Its API/version records must be counted separately from product records.
- The 188 Google Cloud documentation references require their own source/type reconciliation. They must not be added to the 109-product directory count or treated as 188 distinct products.
- The passing CI validates the six configured Python test groups and PHP syntax. It does not prove all 229 Core package directories have behavioral coverage, does not run PHP behavior/integration tests, and does not establish live Google API/OAuth connectivity.

## Follow-up identity-contract test and CI validation — 2026-12-05

- The shared 109-package contract test now accepts both direct manager identity and identity backed by a metadata file referenced by both managers. It also recognizes a canonical package slug where the official directory display label is an alias (for example, the directory label "Google Translate" and the canonical manager name "Google Cloud Translation").
- This is an identity-presence check, not proof that all manager behavior or every status field is equivalent across Python and PHP.
- GitHub Actions run [47529523222](https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB/actions/runs/47529523222) passed: both root and backend CI entry points ran independently; each completed 33 Python tests and PHP syntax validation of 345 files; mirrored runner and reference workflow checks passed.
- A separate python-core-database.yml workflow triggered by the same branch push failed in central database service tests because backend.server.global_ecosystem.global_server_ecosystem.google_server is missing. This is a SERVER-layer import failure, outside this Google Core CI scope; it remains unresolved and must not be represented as a Google Core failure or as fixed.


## Latest CI verification — 2026-12-06

- Push run [47596610437](https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB/actions/runs/47596610437) and PR run [47596612802](https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB/actions/runs/47596612802) both completed successfully.
- In each run, root and backend CI entry points independently passed all six configured Python test groups (**33 passed** each).
- Each entry point completed PHP syntax validation of 345 files. The two entry points therefore performed 690 PHP file syntax checks per workflow run.
- Mirrored runner, README and YAML reference-copy parity checks passed.
- The Android Auto package now has a package-local `test_manager.py`; therefore the historical 43-package no-local-test list is reduced to 42.
- These results do not establish product-specific behavioral coverage for every package, full Python/PHP behavioral parity, official product-profile verification, or live Google API connectivity.


## Inventory refresh and runtime CI expansion — 2026-12-06

- Re-read the complete Google Core subtree through its Git tree: 229 Core package directories were present; the official directory subset remained 109/109.
- All 109 official-directory packages have at least one supported root metadata contract: `product_manifest.json`, `ecosystem_manifest.json`, or `catalog_scope.json`.
- Current metadata partition: 47 packages have a root `product_manifest.json`; of the remaining 62, 47 have `ecosystem_manifest.json` and 15 rely on `catalog_scope.json` without `ecosystem_manifest.json`. Some packages contain more than one metadata file; counts are based on the fallback contract partition.
- Current direct package-local test coverage: 67/109 packages have a visible test file or `tests/` directory; 42/109 do not. A local `test_manifest.py` is structural metadata coverage, not product behavior coverage.
- Added the four-layer runtime test module to both mirrored CI runners as the seventh test group. Push run [47599525143](https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB/actions/runs/47599525143) and PR run [47599528355](https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB/actions/runs/47599528355) both passed: root and backend entry points each reported 36 tests passed and 345 PHP files syntax-checked; mirrored parity checks passed.
- All 109 detailed product profiles remain `pending_product_specific_official_source_verification`. No product-specific profile has been marked verified merely because a folder or manifest exists.


## Final seven-group CI evidence — 2026-12-06

- Push run [47599525143](https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB/actions/runs/47599525143): success.
- PR run [47599528355](https://github.com/RAJESH-KHANDELWAL/SUPREMESETUHUB/actions/runs/47599528355): success.
- Each run executed both mirrored entry points independently. Each entry point passed 36 tests and syntax-checked 345 PHP files.
- The four-layer runtime test group was included in the 36 passing tests.
- PHP syntax checking is not PHP behavioral testing. The 109 product-specific profiles remain pending official-source verification, and live Google connectivity remains unverified.


## Workflow consolidation — 2026-12-06

- The seven-group Google Core runner and PHP syntax validation were promoted into the permanent `.github/workflows/google-core-domain-tests.yml`.
- The temporary `.github/workflows/ci-google-core-ecosystem-temporary.yml` was removed after its equivalent root/backend CI commands passed in push run 47599525143 and PR run 47599528355.
- Both workflow reference copies remain present and byte-identical: `.github/workflow/test_google_core_ecosystem.yml` and `workflow/test_google_core_ecosystem.yml`.
- The permanent workflow run is queued/in progress at the time of this update; its result must be recorded separately.
