# GOOGLE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`

## Provider-to-Core hierarchy

The existing package represents this hierarchy without adding another Google folder:

```text
Google
└── What Google does
    ├── Company and provider operations
    │   ├── Product and service development
    │   ├── Cloud, compute, storage and networking
    │   ├── Search, discovery and information services
    │   ├── Workspace, communication and productivity
    │   ├── AI, machine learning and developer platforms
    │   ├── Advertising, commerce and monetization
    │   ├── Maps, geospatial and location services
    │   ├── Android, devices and smart-home products
    │   ├── Media, video and publishing
    │   ├── Business, education and local services
    │   ├── Identity, security, privacy and compliance
    │   └── Payments, subscriptions, accessibility and other services
    └── Google Core Ecosystem
        ├── Provider catalog and manager
        ├── 19 existing Core responsibility/domain packages
        └── Existing product-specific Core packages
```

The 19 responsibility domains are the classification layer for the existing Google product inventory. They are not additional Google companies and do not duplicate product implementations. Product-specific directories remain at their current paths; domain managers discover and classify them through the canonical inventory.

## Mission

Google Core is the provider-level control plane and canonical capability inventory for Google products and services. It coordinates provider identity, product registration, domain classification, capability metadata, tenant context, policy boundaries, discovery, dependency mapping and readiness.

## Existing package structure

- `manager.py`: canonical Python entry point for status, product/domain discovery, offering inventory and dependency metadata.
- `manager.php`: PHP interoperability facade over the shared result contract.
- `catalog.py`: Google provider identity, product-family registry and Core-to-API references.
- `product_catalog.py`: registered Google runtime offerings and their routing metadata.
- `product_ecosystem_index.json`: product inventory index with existing Core paths and API availability metadata.
- `domain_catalog.py`: 19-domain taxonomy and coverage summary.
- `domain_runtime.py`: shared read-only implementation used by the domain managers.
- `contracts.py`: tenant context, secret references, readiness and result contracts.
- `policy.py`: Core metadata and capability guardrails.
- `module_service.py`: reusable read-only service for individual product Core packages.
- `orchestrator.py`: product/domain discovery, health and dependency metadata.
- `service.py`: public ecosystem status and global registry integration.
- `google_*_core_ecosystem/`: existing product-specific and domain-level Core packages.

**Physical-layout rule:** Keep the current root and existing directories. Do not create a second `google/`, `google_services/` or parallel product tree. Do not move product packages merely to make the conceptual hierarchy look nested; the domain catalog and index provide the logical grouping while preserving import paths.

## Coverage domains — what Google does

1. Provider governance and product lifecycle
2. Identity, access and administration
3. Workspace and collaboration
4. Cloud infrastructure and networking
5. Storage, databases and data platforms
6. AI, machine learning and intelligence
7. Analytics and observability
8. Maps, geospatial and travel
9. Developer and application platform
10. Android and mobile
11. Security, privacy and compliance
12. Advertising, commerce and monetization
13. Search, publishing and discovery
14. Media, video and audio
15. Business, education and local services
16. Payments, wallet and subscriptions
17. Consumer devices and smart home
18. Language, accessibility and productivity
19. Specialty and cross-product services

## Layer ownership

| Layer | Owns |
|---|---|
| Google Core | Provider/product identity, domain classification, capability metadata, lifecycle, policy and readiness |
| Google API Ecosystem | Google API catalogs, OAuth flows, SDK clients, API transport and response normalization |
| Google Storage Ecosystem | Durable records, tenant isolation, retention and backups |
| Google Database Ecosystem | Database engines, schemas, queries, migrations and transactions |
| Google Runtime/Engine | Jobs, retries, queues, scheduling and execution |
| Application/UI | User sessions, consent screens, user workflows and product UI |

Core must not duplicate API clients, token exchange, persistence, queue execution or product UI.

## Security and lifecycle rules

1. Tenant and actor identity must come from the authenticated application layer.
2. Registered capabilities do not prove caller authorization, OAuth consent, product entitlement or API availability.
3. Never commit or expose access tokens, refresh tokens, client secrets or private keys.
4. Use least-privilege scopes and explicit consent; use Cloud IAM/workload identity for Cloud workloads where appropriate.
5. Destructive, administrative, publishing, billing and write operations require explicit authorization and audit.
6. Products without a verified API adapter remain catalog-only or eligibility-gated.
7. Report a live connection only after deployment authentication and provider smoke tests succeed.

## Implementation boundary

This package provides catalog, taxonomy, policy metadata and orchestration. Catalog presence does not mean every Google product has a public API or that an account/project is connected. API credentials and live provider verification are not part of this Core package.


## Indexed product inventory (129)

- **Gmail** (`gmail`) — category `COMMUNICATION`; official API listing: Gmail API; index availability: `API_AVAILABLE`
- **Google Chat** (`google_chat`) — category `COMMUNICATION`; official API listing: Google Chat API; index availability: `API_AVAILABLE`
- **Google Meet** (`meet`) — category `VIDEO_MEETINGS`; official API listing: Google Meet REST API; index availability: `API_AVAILABLE_WITH_ELIGIBILITY_AND_SCOPES`
- **Google Calendar** (`calendar`) — category `SCHEDULING`; official API listing: Google Calendar API; index availability: `API_AVAILABLE`
- **Google Contacts** (`contacts`) — category `CONTACTS`; official API listing: People API; index availability: `API_AVAILABLE`
- **Google Voice** (`google_voice`) — category `COMMUNICATION`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Groups** (`google_groups`) — category `COLLABORATION`; official API listing: Admin SDK Directory API; index availability: `WORKSPACE_ADMIN_ELIGIBILITY_REQUIRED`
- **Google Drive** (`drive`) — category `STORAGE`; official API listing: Google Drive API; index availability: `API_AVAILABLE`
- **Google Docs** (`docs`) — category `PRODUCTIVITY`; official API listing: Google Docs API; index availability: `API_AVAILABLE`
- **Google Sheets** (`sheets`) — category `PRODUCTIVITY`; official API listing: Google Sheets API; index availability: `API_AVAILABLE`
- **Google Slides** (`google_slides`) — category `PRODUCTIVITY`; official API listing: Google Slides API; index availability: `API_AVAILABLE`
- **Google Forms** (`google_forms`) — category `FORMS_AND_SURVEYS`; official API listing: Google Forms API; index availability: `API_AVAILABLE`
- **Google Sites** (`google_sites`) — category `WEBSITE_BUILDER`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Keep** (`google_keep`) — category `NOTES`; official API listing: Google Keep API; index availability: `WORKSPACE_ELIGIBILITY_REQUIRED`
- **Google Tasks** (`tasks`) — category `TASK_MANAGEMENT`; official API listing: Google Tasks API; index availability: `API_AVAILABLE`
- **Google Jamboard** (`google_jamboard`) — category `COLLABORATION`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Workspace Admin** (`google_workspace_admin`) — category `ADMINISTRATION`; official API listing: Admin SDK APIs; index availability: `WORKSPACE_ADMIN_ELIGIBILITY_REQUIRED`
- **Google One** (`google_one`) — category `SUBSCRIPTION_AND_STORAGE_PLAN`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Cloud** (`cloud`) — category `CLOUD_INFRASTRUCTURE`; official API listing: Google Cloud APIs; index availability: `API_AVAILABLE`
- **Firebase** (`firebase`) — category `APP_DEVELOPMENT_AND_BACKEND`; official API listing: Firebase APIs; index availability: `API_AVAILABLE`
- **Google Maps Platform** (`maps`) — category `MAPS_AND_LOCATION`; official API listing: Maps Platform APIs; index availability: `API_AVAILABLE`
- **Google Places** (`google_places`) — category `MAPS_AND_LOCATION`; official API listing: Places API; index availability: `API_AVAILABLE`
- **Google Routes** (`google_routes`) — category `MAPS_AND_LOCATION`; official API listing: Routes API; index availability: `API_AVAILABLE`
- **Google Geocoding** (`google_geocoding`) — category `MAPS_AND_LOCATION`; official API listing: Geocoding API; index availability: `API_AVAILABLE`
- **Google Earth** (`google_earth`) — category `MAPS_AND_GEOSPATIAL`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Search** (`google_search`) — category `SEARCH`; official API listing: Programmable Search Engine API; index availability: `API_AVAILABLE`
- **Google Search Console** (`google_search_console`) — category `SEO_AND_SEARCH_PERFORMANCE`; official API listing: Search Console API; index availability: `API_AVAILABLE`
- **Google Analytics** (`analytics`) — category `ANALYTICS`; official API listing: Google Analytics Data API; index availability: `API_AVAILABLE`
- **Google Tag Manager** (`google_tag_manager`) — category `ANALYTICS_AND_TAGGING`; official API listing: Tag Manager API; index availability: `API_AVAILABLE`
- **Google Ads** (`google_ads`) — category `ADVERTISING`; official API listing: Google Ads API; index availability: `DEVELOPER_TOKEN_AND_ACCOUNT_ELIGIBILITY_REQUIRED`
- **Google Ad Manager** (`google_ad_manager`) — category `ADVERTISING`; official API listing: Google Ad Manager API; index availability: `ACCOUNT_ELIGIBILITY_REQUIRED`
- **Google Play Console** (`google_play_console`) — category `APP_DISTRIBUTION`; official API listing: Google Play Developer APIs; index availability: `DEVELOPER_ACCOUNT_AND_API_ACCESS_REQUIRED`
- **Google Play services** (`google_play_services`) — category `ANDROID_PLATFORM`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Gemini** (`google_gemini`) — category `GENERATIVE_AI`; official API listing: Gemini API; index availability: `API_AVAILABLE_WITH_PROJECT_AND_POLICY_REQUIREMENTS`
- **Vertex AI** (`vertex_ai`) — category `GENERATIVE_AI_AND_ML`; official API listing: Vertex AI API; index availability: `API_AVAILABLE`
- **Google AI Studio** (`google_ai_studio`) — category `GENERATIVE_AI_DEVELOPER_TOOLS`; official API listing: Gemini API; index availability: `API_AVAILABLE`
- **Google Colab** (`google_colab`) — category `NOTEBOOKS_AND_ML`; official API listing: not listed; index availability: `API_AVAILABLE`
- **BigQuery** (`bigquery`) — category `DATA_WAREHOUSE`; official API listing: BigQuery API; index availability: `API_AVAILABLE`
- **Looker Studio** (`look_studio`) — category `BUSINESS_INTELLIGENCE`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Looker** (`looker`) — category `BUSINESS_INTELLIGENCE`; official API listing: Looker API; index availability: `LICENSE_AND_INSTANCE_REQUIRED`
- **Cloud Storage** (`google_cloud_storage`) — category `CLOUD_STORAGE`; official API listing: Cloud Storage JSON API; index availability: `API_AVAILABLE`
- **Cloud DNS** (`google_cloud_dns`) — category `DNS_AND_NETWORKING`; official API listing: Cloud DNS API; index availability: `API_AVAILABLE`
- **Compute Engine** (`google_compute_engine`) — category `COMPUTE`; official API listing: Compute Engine API; index availability: `API_AVAILABLE`
- **Google Kubernetes Engine** (`google_kubernetes_engine`) — category `CONTAINERS`; official API listing: Google Kubernetes Engine API; index availability: `API_AVAILABLE`
- **Cloud Run** (`cloud_run`) — category `SERVERLESS_COMPUTE`; official API listing: Cloud Run API; index availability: `API_AVAILABLE`
- **Cloud Functions** (`cloud_functions`) — category `SERVERLESS_COMPUTE`; official API listing: Cloud Functions API; index availability: `API_AVAILABLE`
- **Cloud SQL** (`cloud_sql`) — category `MANAGED_DATABASES`; official API listing: Cloud SQL Admin API; index availability: `API_AVAILABLE`
- **Pub/Sub** (`pub_sub`) — category `MESSAGING_AND_EVENTS`; official API listing: Pub/Sub API; index availability: `API_AVAILABLE`
- **Google Workspace Marketplace** (`google_workspace_marketplace`) — category `WORKSPACE_EXTENSIONS`; official API listing: Google Workspace Marketplace APIs; index availability: `PUBLISHER_AND_APP_ELIGIBILITY_REQUIRED`
- **YouTube** (`youtube`) — category `VIDEO_AND_CHANNEL`; official API listing: YouTube Data API; index availability: `API_AVAILABLE`
- **YouTube Analytics** (`youtube_analytics`) — category `VIDEO_ANALYTICS`; official API listing: YouTube Analytics API; index availability: `API_AVAILABLE`
- **Google Photos** (`photos`) — category `MEDIA`; official API listing: Google Photos APIs; index availability: `LIMITED_API_AND_SCOPE_AVAILABILITY`
- **Google Play Books** (`google_play_books`) — category `BOOKS_AND_MEDIA`; official API listing: Google Books API; index availability: `API_AVAILABLE_WITH_PRODUCT_SPECIFIC_LIMITS`
- **Google News** (`google_news`) — category `NEWS`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Shopping** (`google_shopping`) — category `COMMERCE_DISCOVERY`; official API listing: Content API for Shopping / Merchant API; index availability: `MERCHANT_ACCOUNT_AND_API_ELIGIBILITY_REQUIRED`
- **Google Business Profile** (`google_business_profile`) — category `LOCAL_BUSINESS_PRESENCE`; official API listing: Business Profile APIs; index availability: `PROJECT_APPROVAL_AND_ACCOUNT_ELIGIBILITY_REQUIRED`
- **Google Cloud Translation** (`google_translate`) — category `LANGUAGE_AND_TRANSLATION`; official API listing: Cloud Translation API; index availability: `API_AVAILABLE`
- **Google Cloud Speech-to-Text** (`google_speech`) — category `AUDIO_AND_SPEECH`; official API listing: Cloud Speech-to-Text API; index availability: `API_AVAILABLE`
- **Google Cloud Text-to-Speech** (`google_text_to_speech`) — category `AUDIO_AND_SPEECH`; official API listing: Cloud Text-to-Speech API; index availability: `API_AVAILABLE`
- **Google Cloud Vision** (`google_vision`) — category `IMAGE_ANALYSIS`; official API listing: Cloud Vision API; index availability: `API_AVAILABLE`
- **Google Cloud Document AI** (`google_document_ai`) — category `DOCUMENT_PROCESSING`; official API listing: Document AI API; index availability: `API_AVAILABLE`
- **Google reCAPTCHA** (`google_recaptcha`) — category `SECURITY_AND_ABUSE_PREVENTION`; official API listing: reCAPTCHA APIs; index availability: `API_AVAILABLE`
- **Google Safe Browsing** (`google_safe_browsing`) — category `SECURITY`; official API listing: Safe Browsing API; index availability: `API_AVAILABLE`
- **Google Identity Services** (`google_identity`) — category `IDENTITY_AND_SIGN_IN`; official API listing: Google Identity Services; index availability: `API_AVAILABLE`
- **Google Authenticator** (`google_authenticator`) — category `MULTI_FACTOR_AUTHENTICATION`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Wallet** (`google_wallet`) — category `DIGITAL_WALLET`; official API listing: Google Wallet API; index availability: `ISSUER_AND_INTEGRATION_ELIGIBILITY_REQUIRED`
- **Google Pay** (`google_pay`) — category `PAYMENTS`; official API listing: Google Pay APIs; index availability: `MERCHANT_AND_REGION_ELIGIBILITY_REQUIRED`
- **Google Flights** (`google_flights`) — category `TRAVEL_SEARCH`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Travel** (`google_travel`) — category `TRAVEL`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Classroom** (`google_classroom`) — category `EDUCATION`; official API listing: Google Classroom API; index availability: `EDUCATION_ACCOUNT_AND_SCOPE_REQUIREMENTS`
- **Google Assignments** (`google_assignments`) — category `EDUCATION`; official API listing: Google Classroom API; index availability: `EDUCATION_PARTNER_ELIGIBILITY_REQUIRED`
- **AppSheet** (`google_appsheet`) — category `NO_CODE_APPLICATIONS`; official API listing: AppSheet API; index availability: `PLAN_AND_ACCOUNT_ELIGIBILITY_REQUIRED`
- **Google Apps Script** (`google_apps_script`) — category `AUTOMATION_AND_DEVELOPER_TOOLS`; official API listing: Apps Script API; index availability: `API_AVAILABLE`
- **Blogger** (`google_blogger`) — category `PUBLISHING_AND_BLOGGING`; official API listing: Blogger API v3; index availability: `API_AVAILABLE`
- **Google Books** (`google_books`) — category `BOOKS_AND_DISCOVERY`; official API listing: Books API; index availability: `API_AVAILABLE`
- **Google Fonts** (`google_fonts`) — category `WEB_DEVELOPMENT`; official API listing: Google Fonts Developer API; index availability: `API_AVAILABLE`
- **Google Developers** (`google_developers`) — category `DEVELOPER_RESOURCES`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Play Console Reporting** (`google_play_console_reporting`) — category `APP_DISTRIBUTION_AND_REPORTING`; official API listing: Google Play Developer Reporting API; index availability: `DEVELOPER_ACCOUNT_AND_API_ACCESS_REQUIRED`
- **Android Management API** (`google_android_management`) — category `ANDROID_ENTERPRISE`; official API listing: Android Management API; index availability: `ENTERPRISE_AND_POLICY_REQUIREMENTS`
- **Play Integrity** (`google_play_integrity`) — category `ANDROID_APP_SECURITY`; official API listing: Play Integrity API; index availability: `APP_AND_PROJECT_CONFIGURATION_REQUIRED`
- **Cloud Identity** (`google_cloud_identity`) — category `IDENTITY_AND_DEVICE_MANAGEMENT`; official API listing: Cloud Identity API; index availability: `ORGANIZATION_ADMIN_ELIGIBILITY_REQUIRED`
- **Google Vault** (`google_vault`) — category `COMPLIANCE_AND_E_DISCOVERY`; official API listing: Google Vault API; index availability: `WORKSPACE_EDITION_AND_ADMIN_ELIGIBILITY_REQUIRED`
- **Google Endpoint Management** (`google_endpoint_management`) — category `DEVICE_MANAGEMENT`; official API listing: Google Workspace Admin SDK; index availability: `WORKSPACE_ADMIN_ELIGIBILITY_REQUIRED`
- **Google Workspace Migrate** (`google_workspace_migrate`) — category `MIGRATION`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Firebase Authentication** (`firebase_authentication`) — category `IDENTITY_AND_AUTHENTICATION`; official API listing: Firebase Authentication APIs; index availability: `API_AVAILABLE`
- **Cloud Firestore** (`cloud_firestore`) — category `DATABASE`; official API listing: Cloud Firestore API; index availability: `API_AVAILABLE`
- **Firebase Realtime Database** (`firebase_realtime_database`) — category `DATABASE`; official API listing: Firebase Realtime Database API; index availability: `API_AVAILABLE`
- **Firebase Hosting** (`firebase_hosting`) — category `WEB_HOSTING`; official API listing: Firebase Hosting API; index availability: `API_AVAILABLE`
- **Firebase App Distribution** (`firebase_app_distribution`) — category `APP_TESTING_AND_DISTRIBUTION`; official API listing: Firebase App Distribution API; index availability: `API_AVAILABLE`
- **Firebase Crashlytics** (`firebase_crashlytics`) — category `APP_QUALITY_AND_CRASH_REPORTING`; official API listing: Firebase APIs; index availability: `API_AVAILABLE`
- **Firebase Remote Config** (`firebase_remote_config`) — category `APP_CONFIGURATION`; official API listing: Remote Config REST API; index availability: `API_AVAILABLE`
- **Firebase Performance Monitoring** (`firebase_performance`) — category `APP_PERFORMANCE`; official API listing: Firebase APIs; index availability: `API_AVAILABLE`
- **Firebase Cloud Messaging** (`firebase_cloud_messaging`) — category `PUSH_NOTIFICATIONS`; official API listing: FCM HTTP v1 API; index availability: `API_AVAILABLE`
- **Firebase App Check** (`firebase_app_check`) — category `APP_ABUSE_PREVENTION`; official API listing: Firebase App Check APIs; index availability: `API_AVAILABLE`
- **Cloud IAM** (`google_cloud_iam`) — category `IDENTITY_AND_ACCESS_MANAGEMENT`; official API listing: Cloud IAM API; index availability: `API_AVAILABLE`
- **Secret Manager** (`google_secret_manager`) — category `SECRETS_MANAGEMENT`; official API listing: Secret Manager API; index availability: `API_AVAILABLE`
- **Cloud Key Management Service** (`google_cloud_kms`) — category `KEY_MANAGEMENT`; official API listing: Cloud KMS API; index availability: `API_AVAILABLE`
- **Cloud Logging** (`google_cloud_logging`) — category `OBSERVABILITY`; official API listing: Cloud Logging API; index availability: `API_AVAILABLE`
- **Cloud Monitoring** (`google_cloud_monitoring`) — category `OBSERVABILITY`; official API listing: Cloud Monitoring API; index availability: `API_AVAILABLE`
- **Cloud Build** (`google_cloud_build`) — category `CI_CD`; official API listing: Cloud Build API; index availability: `API_AVAILABLE`
- **Artifact Registry** (`google_artifact_registry`) — category `ARTIFACT_STORAGE`; official API listing: Artifact Registry API; index availability: `API_AVAILABLE`
- **Cloud Armor** (`google_cloud_armor`) — category `NETWORK_SECURITY`; official API listing: Cloud Armor API; index availability: `API_AVAILABLE`
- **Cloud CDN** (`google_cloud_cdn`) — category `CONTENT_DELIVERY`; official API listing: Compute Engine API; index availability: `API_AVAILABLE`
- **Cloud Load Balancing** (`google_cloud_load_balancing`) — category `NETWORKING`; official API listing: Compute Engine API; index availability: `API_AVAILABLE`
- **Virtual Private Cloud** (`google_cloud_vpc`) — category `NETWORKING`; official API listing: Compute Engine API; index availability: `API_AVAILABLE`
- **Dataflow** (`google_dataflow`) — category `DATA_PROCESSING`; official API listing: Dataflow API; index availability: `API_AVAILABLE`
- **Dataproc** (`google_dataproc`) — category `DATA_PROCESSING`; official API listing: Dataproc API; index availability: `API_AVAILABLE`
- **Cloud Composer** (`google_cloud_composer`) — category `WORKFLOW_ORCHESTRATION`; official API listing: Cloud Composer API; index availability: `API_AVAILABLE`
- **App Engine** (`google_app_engine`) — category `APPLICATION_HOSTING`; official API listing: App Engine Admin API; index availability: `API_AVAILABLE`
- **Vertex AI Search** (`google_vertex_ai_search`) — category `ENTERPRISE_SEARCH_AND_RAG`; official API listing: Vertex AI Search API; index availability: `API_AVAILABLE`
- **Dialogflow** (`google_dialogflow`) — category `CONVERSATIONAL_AI`; official API listing: Dialogflow API; index availability: `API_AVAILABLE`
- **Cloud Natural Language AI** (`google_natural_language`) — category `LANGUAGE_AI`; official API listing: Cloud Natural Language API; index availability: `API_AVAILABLE`
- **Cloud Video Intelligence** (`google_video_intelligence`) — category `VIDEO_ANALYSIS`; official API listing: Cloud Video Intelligence API; index availability: `API_AVAILABLE`
- **Recommendations AI** (`google_recommendations_ai`) — category `PERSONALIZATION`; official API listing: Recommendations AI API; index availability: `API_AVAILABLE`
- **Google AdSense** (`google_adsense`) — category `PUBLISHER_MONETIZATION`; official API listing: AdSense Management API; index availability: `PUBLISHER_ACCOUNT_AND_API_ACCESS_REQUIRED`
- **Google AdMob** (`google_admob`) — category `MOBILE_ADVERTISING`; official API listing: AdMob API; index availability: `PUBLISHER_ACCOUNT_AND_API_ACCESS_REQUIRED`
- **Google Merchant Center** (`google_merchant_center`) — category `COMMERCE_AND_PRODUCT_FEEDS`; official API listing: Merchant API; index availability: `MERCHANT_ACCOUNT_AND_API_ELIGIBILITY_REQUIRED`
- **Street View** (`google_street_view`) — category `MAPS_AND_IMAGERY`; official API listing: Street View APIs; index availability: `API_AVAILABLE`
- **Google Maps Elevation** (`google_maps_elevation`) — category `MAPS_AND_GEOSPATIAL`; official API listing: Elevation API; index availability: `API_AVAILABLE`
- **Google Maps Time Zone** (`google_maps_time_zone`) — category `MAPS_AND_GEOSPATIAL`; official API listing: Time Zone API; index availability: `API_AVAILABLE`
- **Google Maps Directions (legacy)** (`google_maps_directions_legacy`) — category `MAPS_AND_ROUTES`; official API listing: Directions API (Legacy); index availability: `API_AVAILABLE`
- **Google Arts & Culture** (`google_art_and_culture`) — category `ARTS_AND_CULTURE`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Podcasts** (`google_podcasts`) — category `AUDIO_AND_MEDIA`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Duo** (`google_duo`) — category `COMMUNICATION`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Play Games** (`google_play_games`) — category `GAMING`; official API listing: Google Play Games Services API; index availability: `GAME_AND_PROJECT_ELIGIBILITY_REQUIRED`
- **Google Family Link** (`google_family_link`) — category `FAMILY_AND_DEVICE_CONTROLS`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Store** (`google_store`) — category `HARDWARE_COMMERCE`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Pixel** (`google_pixel`) — category `HARDWARE`; official API listing: not listed; index availability: `API_AVAILABLE`
- **Google Nest** (`google_nest`) — category `SMART_HOME`; official API listing: Google Home APIs (eligible device/project use cases); index availability: `API_AVAILABLE`

## Folder and implementation standards

- Canonical direct product folder: `google_<product_slug>_core_ecosystem/` with `manager.py` and `manager.php` directly inside.
- No extra Google/product/core/features/endpoints/methods subfolders in this product layout.
- Existing correct paths remain. Verify tree before creating; correct only wrong/missing entries, never duplicate folders.
- Core metadata describes product capabilities, lifecycle, availability, eligibility, language/region, privacy/security, use cases and official references; API transport belongs to API layer.
- Python and PHP should have parity. Catalog inclusion does not imply entitlement or live connection.
- Official API claims and product lifecycle/availability must be verified against Google's current docs; mark unknown or absent APIs explicitly instead of inventing details.

## Official sources

- https://cloud.google.com/products
- https://docs.cloud.google.com/docs/product-list
- https://developers.google.com/
