# Google Core Product Package File Audit

**Audit date:** 2026-12-05  
**Branch:** `google-core-audit-20261205`  
**Scope:** 109 official Google Products Directory snapshot package folders  
**Source inventory:** `backend/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json`  
**Audit method:** GitHub Contents API directory listings on `main`; this is a file-presence audit, not runtime validation.

## Results

| Check | Result |
|---|---:|
| Official directory snapshot entries | 109 |
| Dedicated package directories checked | 109 |
| Missing `README.md` | 1 |
| Missing expected `product_manifest.json` | 63 |
| Packages without a directly visible test file or `tests/` directory | 44 |
| Existing package files overwritten | 0 |
| Runtime tests executed during this audit | 0 |

## Interpretation

- The 109 dedicated package folders exist; this audit does not challenge the existing folder-coverage result.
- A missing `product_manifest.json` does **not** automatically mean the package has no manifest. Many established packages contain `ecosystem_manifest.json`; those files must be reviewed for schema and import compatibility before deciding whether a canonical product manifest should be added.
- Packages without a directly visible test file may still be covered by shared/provider-level tests. Test discovery and execution are required before declaring them untested.
- This audit does not establish product-specific research completeness, API availability, OAuth readiness, or live Google connectivity.

## Missing expected product manifest

The following official package folders did not expose a root-level `product_manifest.json` in the directory listing:

- `google_android_core_ecosystem`
- `google_chrome_core_ecosystem`
- `google_contacts_core_ecosystem`
- `google_fitbit_core_ecosystem`
- `google_flights_core_ecosystem`
- `google_gemini_core_ecosystem`
- `google_gmail_core_ecosystem`
- `google_assistant_core_ecosystem`
- `google_authenticator_core_ecosystem`
- `google_calendar_core_ecosystem`
- `google_chat_core_ecosystem`
- `google_classroom_core_ecosystem`
- `google_docs_core_ecosystem`
- `google_earth_core_ecosystem`
- `google_family_link_core_ecosystem`
- `google_fit_core_ecosystem`
- `google_fonts_core_ecosystem`
- `google_forms_core_ecosystem`
- `google_home_core_ecosystem`
- `google_keep_core_ecosystem`
- `google_meet_core_ecosystem`
- `google_nest_core_ecosystem`
- `google_news_core_ecosystem`
- `google_one_core_ecosystem`
- `google_pay_core_ecosystem`
- `google_play_core_ecosystem`
- `google_play_books_core_ecosystem`
- `google_play_games_core_ecosystem`
- `google_sheets_core_ecosystem`
- `google_sites_core_ecosystem`
- `google_slides_core_ecosystem`
- `google_tasks_core_ecosystem`
- `google_translate_core_ecosystem`
- `google_trends_core_ecosystem`
- `google_tv_core_ecosystem`
- `google_voice_core_ecosystem`
- `google_wallet_core_ecosystem`
- `google_pixel_core_ecosystem`
- `google_search_core_ecosystem`
- `google_shopping_core_ecosystem`
- `google_street_view_core_ecosystem`
- `google_travel_core_ecosystem`
- `google_waze_core_ecosystem`
- `google_youtube_core_ecosystem`
- `google_youtube_kids_core_ecosystem`
- `google_youtube_music_core_ecosystem`
- `google_android_enterprise_core_ecosystem`
- `google_blogger_core_ecosystem`
- `google_business_profile_core_ecosystem`
- `google_chromeos_core_ecosystem`
- `google_ads_core_ecosystem`
- `google_admob_core_ecosystem`
- `google_adsense_core_ecosystem`
- `google_ad_manager_core_ecosystem`
- `google_analytics_core_ecosystem`
- `google_cloud_core_ecosystem`
- `google_maps_platform_core_ecosystem`
- `google_search_console_core_ecosystem`
- `google_merchant_center_core_ecosystem`
- `google_tag_manager_core_ecosystem`
- `google_firebase_core_ecosystem`
- `google_flutter_core_ecosystem`
- `google_tensorflow_core_ecosystem`

## Remediation completed in this branch

- Added the missing `README.md` for Google Assistant.
- Added a canonical `product_manifest.json` for Google Assistant.
- Preserved the existing Python and PHP managers.
- The new manifest explicitly records product-specific research as pending and does not claim API availability or a live connection.
- Updated `scaffold_google_official_products.py` so newly generated manifests use the established `product_id` / `product_name` identity fields, explicit pending API status, and a metadata-only security boundary.
- Normalized generated product IDs by removing a leading `google_` from the inventory slug and fixed generated manager class names so names such as Google Drive do not become `GoogleGoogleDriveCoreManager`.
- Added `test_scaffold_google_official_products.py` with four unit tests for manifest identity, metadata-only manager declarations, class naming, and generated file set.
- Connected that test file to the existing `.github/workflows/google-core-domain-tests.yml` workflow so it runs alongside the established Google Core test commands on pull requests to `main`.

## Validation status

- GitHub confirms the new and updated files were committed to the audit branch.
- The new unit tests have **not yet been executed** in a Python environment.
- No CI workflow run or successful test result is claimed.

## Next remediation sequence

1. Inspect each of the 63 packages and compare `ecosystem_manifest.json`, `catalog_scope.json`, manager imports and tests.
2. Add compatibility manifests only where justified; never overwrite richer package metadata.
3. Add or connect focused tests for packages lacking direct tests.
4. Verify Python/PHP metadata parity and execute the relevant test suites.
5. Update the audit with test run IDs, outcomes and verified package-level evidence.
