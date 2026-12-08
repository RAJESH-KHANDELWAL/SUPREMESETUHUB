# Google CORE / API / ENGINE Inventory Reconciliation

**Audit date:** 2026-12-07  
**Branch:** `google-engine-ci-parity-2026-12-06`  
**Scope:** Direct-child ecosystem package directories and the three checked-in canonical inventory files.  
**Method:** GitHub Contents API directory listings plus JSON/Python catalog parsing. This is a repository structure and catalog reconciliation, not a Google-wide official product census or runtime integration test.

## Verified counts

| Layer | Canonical catalog records | Google provider product folders | Additional product folders beyond canonical catalog |
|---|---:|---:|---:|
| CORE | 129 | 229 `*_core_ecosystem` | 100 |
| API | 129 | 154 `*_api_ecosystem` | 25 |
| ENGINE | 147 | 147 `*_engine_ecosystem` | 0 |

**Exact counting locations (important):**
- CORE product folders are counted inside `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`.
- API product folders are counted inside `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/`.
- ENGINE product folders are counted inside `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`.
- The parent layer roots contain 82 CORE, 62 API, and a provider-level ENGINE root respectively; those parent-root counts are not the Google product-folder counts.
- Support directories such as `identity`, `registry`, `authentication`, `endpoints`, `runtime`, and `tests` are excluded from product-folder totals.

## Cross-layer checks

- CORE `product_ecosystem_index.json`: 129 unique product records.
- API `product_catalog.py`: 129 unique product IDs and 129 unique API folder references.
- CORE and API product IDs match exactly: no missing IDs on either side.
- All 129 CORE folders referenced by the CORE catalog exist.
- All 129 API folders referenced by the API catalog exist.
- API's additional 25 ecosystem folders exist on disk but are not in the canonical 129-record catalog. The API README already directs maintainers to preserve these folders and verify their Core mapping and purpose before catalog inclusion.
- ENGINE index and mapping matrix each contain 147 records; all 147 direct ENGINE ecosystem folders match the inventory.
- ENGINE composition: 129 canonical CORE-aligned packages plus 18 supplemental ENGINE namespaces.
- ENGINE mapping matrix: 0 records are `SOURCE_LISTED_NOT_TECHNICALLY_MAPPED`; 135 records have official technical evidence recorded (Google Gmail, Drive, Calendar, Chat, Meet, Contacts, Docs, Sheets, Forms, Apps Script, Cloud Storage, Maps Routes, Cloud Run, Pub/Sub, Cloud Translation, BigQuery, Firestore, Analytics Admin and Data APIs, Vision, Speech-to-Text, Text-to-Speech, Places, Geocoding, Android Management, AdMob, Artifact Registry, Cloud Build, Cloud DNS, Secret Manager, Video Intelligence, Cloud Monitoring, Cloud KMS, Cloud Logging, Google Ads, AdSense, Maps Elevation, Workspace Admin SDK, Cloud IAM, Firebase Realtime Database, Search Console, YouTube Data API, Cloud Functions, Cloud Identity, Firebase Authentication, Maps Time Zone, Directions API (Legacy), Google Slides API, Google Tasks API, Cloud SQL Admin API, Kubernetes Engine API, Document AI API and reCAPTCHA Enterprise API, Cloud Armor, Cloud CDN, Cloud Load Balancing, VPC networking, Dataflow, Dataproc, Dialogflow CX and Vertex AI Search/Discovery Engine). These last eight mappings use documented Compute Engine API resources and do not imply separate dedicated APIs. This is documentation-backed capability mapping, not proof of completed live integrations.

## Why CORE and API remain at 129 in the canonical catalogs

The 129 entries are the shared canonical product-level inventory, not exhaustive counts of every product family, service, cloud offering, API, API version, endpoint, operation, SDK, feature, or internal subsystem.

CORE's 229 direct package folders include 100 additional domain, family, service, shared, or technical namespaces outside the canonical 129-record product index. The existing CORE implementation/audit documents separately describe the official Google Products Directory snapshot and its additional Google Cloud/technical packages. Those namespaces must be classified and reconciled before being promoted into the canonical product catalog.

API's 25 additional package folders are not automatically 25 verified public APIs. API status is currently 109 `NOT_VERIFIED` and 20 `NO_OFFICIAL_API_RECORDED`; these are repository verification states, not proof that an API is absent or available.

## Counting rules going forward

1. Keep canonical product identity counts separate from package-directory counts.
2. Count API surfaces, API versions, resources, methods/operations, endpoints, SDKs and service groups in their own inventories when supported by official documentation.
3. Classify additional folders as product, service, sub-product, family/domain, shared infrastructure, legacy, or technical namespace before changing canonical product counts.
4. Do not create synthetic API endpoints, versions, operations, or product records to inflate totals.
5. Do not mark an API verified or an ENGINE capability implemented from folder presence alone.
6. Record official source URLs and the exact evidence for each promoted mapping.
7. Preserve existing directories and contracts until their role and dependencies are reviewed.

## Conclusion

The correct provider-root comparison is **CORE 129 catalog / 229 product folders; API 129 catalog / 154 product folders; ENGINE 147 inventory / 147 product folders**. Do not confuse these nested provider-root counts with the 82 CORE and 62 API directories at their parent layer roots. Therefore, CORE and API do contain additional ecosystem package namespaces beyond 129, but the evidence does not justify calling all of them additional canonical Google products or verified APIs.

The ENGINE mapping baseline now records 135 packages with official technical evidence, 0 pending technical mapping, and 0 verified live integrations. This audit does not claim live Google connectivity and does not report CI as passed.


## Additional official technical evidence mappings (2026-12-08)

The latest mapping batch added product-specific official Google API references for Google Classroom, Google Tag Manager, Google Ad Manager (REST Beta scope only), YouTube Analytics, Cloud Composer, Cloud Natural Language, Colab, Google Photos (app-created media boundary), Firebase App Distribution, Firebase Crashlytics (alpha scope only), Firebase App Check, Google Business Profile and its Performance API, Google Wallet Objects, Google OpenID Connect, and Google Play Developer Reporting (beta/alpha reference scope). App Engine and Google Analytics package scope metadata were also reconciled with their existing matrix entries.

All newly mapped records keep `live_connection_verified: false`. Product-specific ENGINE adapters, OAuth grants, API quotas, account permissions, alpha/beta availability, and live execution are not inferred from documentation. Google Safe Browsing remains subject to its official non-commercial-use restriction and is not included in this batch.


## Additional official technical evidence mappings (2026-12-08 — batch 2)

Added official API references and bounded capabilities for Google Earth Engine, Google Play Games Services, Google Fonts Developer API, Google Keep API (enterprise administration scope), Google Books API v1, and Google Maps Platform (limited to Places API New and Routes API v2, not the full Maps Platform catalogue). Each remains documentation-backed only; runtime adapter and live connectivity are not claimed.


## Additional official technical evidence mappings (2026-12-08 — batch 3)

Added product-specific official documentation for Chrome Web Store v2 and Chrome Management, Google Merchant API, Nest Smart Device Management, Google Home APIs for Android, Google Vault, Workspace Marketplace licensing, and Google Health API v4 as the supported successor to the Fitbit Web API (turned off November 2, 2026). The Chrome and ChromeOS supplemental namespaces are mapped to their distinct Chrome Management/Store scopes. Eligibility, OAuth, administrator privileges and platform limitations are documented as prerequisites, not assumed capabilities.


## Additional official technical evidence mappings (2026-12-08 — batch 4)

Added product-scoped documentation for Firebase Management API, Gemini Interactions API, Gemini Enterprise Agent Platform REST (current successor branding for the Vertex AI platform surface), Google AI Studio's Gemini API key/developer workflow, Looker API 4.0, Google Books API as the supported public Play Books content interface, Blogger API v3, People API, Google Play Developer API, Custom Search JSON API (closed to new customers; transition deadline January 1, 2027), Android Management API, the combined Android/Chrome Endpoint Management surface, AI Commerce Search/Retail API (successor to Recommendations AI), and the deprecated classic Google Sites Data API. The documented lifecycle and product boundaries are included in package scope metadata.


## Additional official technical evidence mappings (2026-12-08 — batch 5)

Added Google Pay Android/Web client APIs, Google Trends limited-access alpha, legacy Google Fit APIs (existing integrations only until end of 2026; migration guidance to Google Health API/Health Connect), TensorFlow and Flutter SDK API references, Android platform SDK, Google Play services client SDK collection, Navigation Connect API as the current Waze integration path (preview; Waze Transport SDK ended support 2026-11-01), Maps extension API scope, Google Cloud Resource Manager/Service Usage control-plane scope, Merchant API as the merchant-side Shopping integration, and Android TV Input Framework. Each entry is explicitly bounded to the documented client SDK or API surface.


## Final 147-package disposition (2026-12-08)

- `OFFICIAL_TECHNICAL_EVIDENCE_FOUND`: 135 packages. These include REST APIs, SDK/framework API references, partner-only integrations and bounded admin/control-plane scopes. This count is not a runtime-adapter count.
- `NO_PUBLIC_API_DOCUMENTED`: 9 products — Google One, Google News, Google Authenticator, Google Arts & Culture, Google Family Link, Google Store, Google Pixel, YouTube Kids and YouTube Music. Product/help references and audit reasons are recorded; no speculative API adapter is declared.
- `PRODUCT_RETIRED_OR_MERGED`: 3 products — Google Jamboard (wound down 2024-12-31), Google Podcasts (discontinued 2024), and Google Duo (merged into Google Meet in 2022). They are not counted as active API integrations.
- `SOURCE_LISTED_NOT_TECHNICALLY_MAPPED`: 0 packages. All 147 inventory rows now have a reviewed disposition.
- `LIVE_INTEGRATION_VERIFIED`: 0. Documentation evidence, partner eligibility and SDK references do not establish an implemented adapter or live connection.

The manager, PHP facade, Python product index validator, structure audit and tests now recognize the two explicit no-public-API/retired statuses and reconcile all 147 rows without falsely counting those rows as API-enabled.
