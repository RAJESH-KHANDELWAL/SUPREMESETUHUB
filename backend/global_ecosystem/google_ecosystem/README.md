# GOOGLE ECOSYSTEM

Canonical global hierarchy: `backend/global_ecosystem/google_ecosystem/`

Each Google product is represented by an independent `google_*_ecosystem/` namespace. The directory names are derived from the existing 129-entry Google product catalog in `backend/global_ecosystem/google_ecosystem/runtime/service.py`.

## Architecture boundaries

- This directory owns global product ecosystem namespaces and the product index.
- Google CORE remains under `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`.
- Google API remains under `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/`.
- Google provider catalog and runtime metadata now live under `runtime/` in this canonical global ecosystem namespace.
- Namespace creation does not mean a product has a working API integration or live credentials.

## Product namespaces

- `google_gmail_ecosystem/`
- `google_chat_ecosystem/`
- `meet_ecosystem/`
- `google_calendar_ecosystem/`
- `google_contacts_ecosystem/`
- `google_voice_ecosystem/`
- `google_groups_ecosystem/`
- `google_drive_ecosystem/`
- `docs_ecosystem/`
- `sheets_ecosystem/`
- `google_slides_ecosystem/`
- `google_forms_ecosystem/`
- `google_sites_ecosystem/`
- `google_keep_ecosystem/`
- `tasks_ecosystem/`
- `google_jamboard_ecosystem/`
- `google_workspace_admin_ecosystem/`
- `google_one_ecosystem/`
- `cloud_ecosystem/`
- `firebase_ecosystem/`
- `maps_ecosystem/`
- `google_places_ecosystem/`
- `google_routes_ecosystem/`
- `google_geocoding_ecosystem/`
- `google_earth_ecosystem/`
- `google_search_ecosystem/`
- `google_search_console_ecosystem/`
- `analytics_ecosystem/`
- `google_tag_manager_ecosystem/`
- `google_ads_ecosystem/`
- `google_ad_manager_ecosystem/`
- `google_play_console_ecosystem/`
- `google_play_services_ecosystem/`
- `google_gemini_ecosystem/`
- `vertex_ai_ecosystem/`
- `google_ai_studio_ecosystem/`
- `google_colab_ecosystem/`
- `bigquery_ecosystem/`
- `look_studio_ecosystem/`
- `looker_ecosystem/`
- `google_cloud_storage_ecosystem/`
- `google_cloud_dns_ecosystem/`
- `google_compute_engine_ecosystem/`
- `google_kubernetes_engine_ecosystem/`
- `cloud_run_ecosystem/`
- `cloud_functions_ecosystem/`
- `cloud_sql_ecosystem/`
- `pub_sub_ecosystem/`
- `google_workspace_marketplace_ecosystem/`
- `youtube_ecosystem/`
- `youtube_analytics_ecosystem/`
- `photos_ecosystem/`
- `google_play_books_ecosystem/`
- `google_news_ecosystem/`
- `google_shopping_ecosystem/`
- `google_business_profile_ecosystem/`
- `google_translate_ecosystem/`
- `google_speech_ecosystem/`
- `google_text_to_speech_ecosystem/`
- `google_vision_ecosystem/`
- `google_document_ai_ecosystem/`
- `google_recaptcha_ecosystem/`
- `google_safe_browsing_ecosystem/`
- `google_identity_ecosystem/`
- `google_authenticator_ecosystem/`
- `google_wallet_ecosystem/`
- `google_pay_ecosystem/`
- `google_flights_ecosystem/`
- `google_travel_ecosystem/`
- `google_classroom_ecosystem/`
- `google_assignments_ecosystem/`
- `google_appsheet_ecosystem/`
- `google_apps_script_ecosystem/`
- `google_blogger_ecosystem/`
- `google_books_ecosystem/`
- `google_fonts_ecosystem/`
- `google_developers_ecosystem/`
- `google_play_console_reporting_ecosystem/`
- `google_android_management_ecosystem/`
- `google_play_integrity_ecosystem/`
- `google_cloud_identity_ecosystem/`
- `google_vault_ecosystem/`
- `google_endpoint_management_ecosystem/`
- `google_workspace_migrate_ecosystem/`
- `firebase_authentication_ecosystem/`
- `cloud_firestore_ecosystem/`
- `firebase_realtime_database_ecosystem/`
- `firebase_hosting_ecosystem/`
- `firebase_app_distribution_ecosystem/`
- `firebase_crashlytics_ecosystem/`
- `firebase_remote_config_ecosystem/`
- `firebase_performance_ecosystem/`
- `firebase_cloud_messaging_ecosystem/`
- `firebase_app_check_ecosystem/`
- `google_cloud_iam_ecosystem/`
- `google_secret_manager_ecosystem/`
- `google_cloud_kms_ecosystem/`
- `google_cloud_logging_ecosystem/`
- `google_cloud_monitoring_ecosystem/`
- `google_cloud_build_ecosystem/`
- `google_artifact_registry_ecosystem/`
- `google_cloud_armor_ecosystem/`
- `google_cloud_cdn_ecosystem/`
- `google_cloud_load_balancing_ecosystem/`
- `google_cloud_vpc_ecosystem/`
- `google_dataflow_ecosystem/`
- `google_dataproc_ecosystem/`
- `google_cloud_composer_ecosystem/`
- `google_app_engine_ecosystem/`
- `google_vertex_ai_search_ecosystem/`
- `google_dialogflow_ecosystem/`
- `google_natural_language_ecosystem/`
- `google_video_intelligence_ecosystem/`
- `google_recommendations_ai_ecosystem/`
- `google_adsense_ecosystem/`
- `google_admob_ecosystem/`
- `google_merchant_center_ecosystem/`
- `google_street_view_ecosystem/`
- `google_maps_elevation_ecosystem/`
- `google_maps_time_zone_ecosystem/`
- `google_maps_directions_legacy_ecosystem/`
- `google_art_and_culture_ecosystem/`
- `google_podcasts_ecosystem/`
- `google_duo_ecosystem/`
- `google_play_games_ecosystem/`
- `google_family_link_ecosystem/`
- `google_store_ecosystem/`
- `google_pixel_ecosystem/`
- `google_nest_ecosystem/`


## Official inventory and count policy

The provider-level read-only inventory is exposed by `official_inventory.py` and
`manager.py` (with a PHP status counterpart in `manager.php`). It references
Google-owned public catalogs:

- Google products: https://about.google/products/
- Google Cloud products: https://cloud.google.com/products
- Google Cloud quick reference: https://docs.cloud.google.com/docs/product-list
- Google developer products: https://developers.google.com/products
- Google Workspace developer products: https://developers.google.com/workspace/products
- Google API Discovery directory: https://discovery.googleapis.com/discovery/v1/apis

### Counting rules

- Do not claim a single Google-wide total: the official directories overlap.
- The existing 76-name consumer directory and 138-entry Cloud quick-reference
  are checked-in snapshots, not live counts. Their source snapshots require refresh.
- Google Cloud currently advertises 150+ products; that is a headline, not an exact
  itemized total.
- API Discovery entries are API/version records, not product counts.
- A namespace folder is not proof of a current Google offering, a public API,
  or a working integration.
- Keep source URL, retrieval date, displayed name, category, status, and entity
  identity with each future imported record. Deduplicate only after matching
  entities across catalogs.

The inventory manager is metadata-only. It does not make network calls, use
credentials, or imply live connectivity.

## Official Google source ingestion

The opt-in synchronizer is official_source_sync.py. It fetches only the six Google-owned
sources listed in official_source_registry.json and writes dated JSON snapshots to
official_data/ (one file per source).

Run from the repository root:

```bash
python -m backend.global_ecosystem.google_ecosystem.official_source_sync
```

Importing the module does not make network requests. Each source is refreshed
independently, so one failed endpoint does not discard successful snapshots.
HTML extraction records Google-hosted links and retains source headings; it does
not assert that every link is a separately sold product. The API Discovery source
stores API/version records separately. Every snapshot includes its retrieval time.


## Domain-specific Google official data views

The following folders provide read-only, domain-scoped views of the same canonical
official source registry. They do not maintain independent product totals:

- API: `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/google_official_data/`
- CORE: `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/google_official_data/`
- ENGINE: `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/google_official_data/`
- SERVER: `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/google_official_data/`
- DATABASE: `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/google_official_data/`
- STORAGE: `backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/google_official_data/`

Each view has `README.md`, `catalog_scope.json`, `manager.py`, `manager.php` and
`test_manager.py`. Domain names are repository classifications, not Google-official
taxonomy labels. Official identity and evidence remain in the canonical registry
and source snapshots.
