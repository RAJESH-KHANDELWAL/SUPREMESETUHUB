# Google Ecosystem — Master Architecture Blueprint

**Canonical root:** `backend/global_ecosystem/google_ecosystem/`  
**Provider:** Google / Alphabet product families  
**Blueprint revision:** 2026-12-04  
**Evidence policy:** Google-owned primary sources first; repository taxonomy is never presented as Google's own taxonomy.

## 1. Mission and boundary

This repository models Google's publicly documented product, service, developer, API and infrastructure surfaces. It is an evidence-backed inventory and software architecture map. It is **not** a claim to reproduce Google's private internal infrastructure, source code, unreleased products, internal server fleet, proprietary algorithms, or confidential operating systems.

The inventory has several independent dimensions:

1. **Official identity** — exact name, official canonical URL, publisher, source record and source retrieval date.
2. **Offering type** — product, service, API, SDK, developer tool, platform, device, subscription, program, feature, documentation page or legacy/retired item.
3. **Lifecycle** — current, preview, beta, deprecated, sunset, retired, renamed, region-limited, restricted, unknown.
4. **Technical layer** — core, API, engine, server, storage, database and cloud, where applicable.
5. **Evidence confidence** — official-source verified, official-source candidate, repository-defined grouping, pending verification.
6. **Availability** — global, country/region limited, account/plan restricted, device restricted, developer access restricted, unknown.

## 2. Authoritative source hierarchy

Use these Google-owned sources as the primary evidence set:

| Source | Canonical URL | What it establishes | Counting rule |
|---|---|---|---|
| Google products directory | https://about.google/products/ | Consumer, business and developer-facing product names displayed in its filters | Filters overlap; exact-name deduplication only within a dated snapshot |
| Google Cloud commercial catalog | https://cloud.google.com/products | Cloud product positioning and category groupings | “150+” is a marketing threshold, not an exact itemized total |
| Google Cloud documentation product reference | https://docs.cloud.google.com/docs/product-list | Documented Cloud product/service references | Count listed entries in a dated snapshot; distinguish products from APIs, tools and solutions |
| Google for Developers | https://developers.google.com/products | Developer platforms, tools, programs and product families | Do not treat programs, docs, tools and products as equivalent entities |
| Google Workspace developer products | https://developers.google.com/workspace/products | Workspace apps, APIs, Apps Script, add-ons and Chat apps | An app, API, extension and developer platform are separate entity types |
| Google API Discovery | https://discovery.googleapis.com/discovery/v1/apis | API identifiers, versions, titles and discovery documents | Count API/version records, never products |
| Android Developers | https://developer.android.com/ | Android platform, SDKs, Jetpack, Play and device developer surfaces | Split platform, library, tool, service and API records |
| Firebase documentation | https://firebase.google.com/docs | Firebase products and developer capabilities | Separate Firebase product family from underlying Google Cloud services |
| Google Maps Platform | https://developers.google.com/maps | Maps APIs, SDKs, services and platform products | API/service/version counts are not product counts |
| Google Ads API | https://developers.google.com/google-ads/api | Ads API versions, resources, services and developer lifecycle | Keep API versions and resource schemas separate |
| YouTube APIs | https://developers.google.com/youtube | YouTube Data, Analytics, Reporting and player APIs | Separate APIs, methods, resources and products |
| Google Cloud API docs | https://cloud.google.com/apis | Cloud APIs and service endpoints | API catalog is not the Cloud product catalog |

A source snapshot must record the exact URL, UTC retrieval timestamp, response type, parser version, record count, source-specific count semantics and any extraction limitations.

## 3. Entity model — do not flatten unlike things

Each catalog record should use a stable internal `entity_id` and the following fields where known:

- `entity_id`: stable repository identifier; do not derive solely from display name.
- `display_name`: exact official display label.
- `canonical_name`: normalized internal name.
- `entity_type`: one of product, service, api, api_version, sdk, library, platform, tool, program, device, subscription, feature, documentation, solution, legacy_item.
- `publisher`: Google LLC, Google Cloud, Google Workspace, Android, Firebase, YouTube, or the precise documented publisher label.
- `official_url`: official detail or documentation URL.
- `source_id`, `source_url`, `retrieved_at_utc`: evidence provenance.
- `source_category`: source's own category, if explicitly present; never infer it silently.
- `lifecycle_status`: current, preview, beta, deprecated, sunset, retired, renamed, unknown.
- `availability_scope`: global, regional, country_limited, plan_limited, account_limited, device_limited, unknown.
- `api_ids`, `api_versions`, `sdk_ids`: related API and developer references, not product aliases.
- `parent_entity_id`, `related_entity_ids`: hierarchy and cross-product relationships.
- `layer_applicability`: explicit list of applicable technical layers.
- `verification_status`: OFFICIAL_VERIFIED, OFFICIAL_CANDIDATE, REPOSITORY_DEFINED, PENDING_VERIFICATION, RETIRED_VERIFIED.
- `notes`: concise evidence-based qualification.

Deduplicate only when official URLs, publisher identity, documented aliases and source context support the match. Similar names do not prove identity. Preserve source-specific records even when they resolve to the same canonical entity.

## 4. Technical layer definitions

These are **repository architecture layers**, not a claim that Google publishes this exact seven-layer taxonomy.

### CORE
Product identity and domain contract: product metadata, configuration model, lifecycle, feature boundaries, policy, permissions concepts, version compatibility, dependency declarations and product-level orchestration contracts.

### API
Public interfaces: REST/gRPC/GraphQL where documented, API Discovery metadata, endpoints, resources, methods, request/response schemas, authentication, OAuth scopes, IAM permissions, quotas, pagination, errors, client libraries, webhooks, deprecation and version support.

### ENGINE
Execution and processing: compute abstractions, runtimes, schedulers, jobs, event processing, build/CI execution, model inference/training, workflow execution, orchestration and scaling behavior. Do not place a product here merely because it uses CPUs.

### SERVER
Service delivery and hosting: application hosting, managed service endpoints, control-plane/data-plane boundaries where publicly documented, networking, load balancing, ingress/egress, edge delivery, runtime operations, availability and deployment models. Do not invent Google server hardware or internal topology.

### STORAGE
Persistence and data movement: object, block, file and archival storage, cache where appropriate, backup, restore, replication, transfer, retention, encryption and durability documentation.

### DATABASE
Database and data-platform behavior: relational, document, key-value, graph, time-series, search/index, warehouse and analytical database capabilities. A data warehouse or analytics platform must be classified by documented capabilities, not just by its name.

### CLOUD
Google Cloud provider-level scope: projects, organizations, folders, billing accounts, IAM, resource hierarchy, regions/zones, service enablement, quotas, networking, Marketplace, deployment/resource management, compliance, support and Cloud product catalog. Cloud is a provider/platform grouping; it is not a substitute for the six technical layers.

## 5. Applicability matrix

Not every Google product needs seven folders. Record applicability explicitly:

| Product family | CORE | API | ENGINE | SERVER | STORAGE | DATABASE | CLOUD |
|---|---:|---:|---:|---:|---:|---:|---:|
| Consumer apps (Gmail, Photos, Maps) | Yes | If public API exists | Usually N/A | Usually N/A | Only documented storage surface | Only documented database surface | Usually N/A |
| Workspace apps | Yes | Yes, app-specific APIs | Apps Script/workflows where relevant | Hosting only where documented | Drive/file APIs where relevant | Usually N/A | Workspace is not automatically a Cloud service |
| Android / Play | Yes | Developer APIs where applicable | Build/runtime tooling | Distribution/backend only where documented | N/A unless product exposes it | N/A unless product exposes it | Google Cloud dependencies are separate |
| Firebase | Yes | SDKs/APIs | Functions, App Hosting, Extensions as applicable | Hosting/runtime services | Storage/backup as applicable | Firestore/Realtime Database | Cloud integration mapped separately |
| Google Cloud products | Yes | Usually | Where execution/processing exists | Where service delivery exists | Where persistence exists | Where database semantics exist | Yes |
| Ads / Analytics | Yes | Public APIs where available | Reporting/processing where documented | Only explicit hosting services | Export/storage integrations where documented | Analytics/warehouse only where documented | Cloud export destination is a relationship, not product identity |
| Maps Platform | Yes | Core public surface | Routing/processing only as documented | Service delivery is provider-managed; do not invent server folder semantics | Usually N/A | Usually N/A | Separate from Google Cloud product classification |
| Devices / ChromeOS | Yes | Public developer interfaces where available | OS/runtime concepts | Device management only where documented | Local/cloud sync only where documented | Usually N/A | Enterprise Cloud management is a related service |

## 6. Canonical repository layout

Keep the global inventory and provider evidence at:

```text
backend/global_ecosystem/google_ecosystem/
  README.md
  GOOGLE_ECOSYSTEM_MASTER_BLUEPRINT.md
  official_source_registry.json
  official_catalog_manifest.json
  layer_mapping_policy.json
  official_directory_snapshot_2026_12_04.py
  official_inventory.py
  official_source_sync.py
  runtime/
  official_data/
  test_official_inventory.py
  test_official_source_sync.py
  google_<product>_ecosystem/
```

Keep shared layer roots in their existing locations:

```text
backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/
backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/
backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/
backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/
backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/
backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/
backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud/
```

Each product-layer package should have, when that layer is applicable:

```text
google_<product>_<layer>_ecosystem/
  README.md
  catalog_scope.json
  manager.py
  manager.php
  test_manager.py
```

A folder scaffold alone is not evidence of implementation. Its README and catalog_scope must state whether it is official-source mapped, repository-defined, not applicable or pending verification. Do not create empty layer folders just to force every product into every layer.

## 7. Catalog and implementation status vocabulary

- `OFFICIAL_VERIFIED`: current official source directly supports the exact entity.
- `OFFICIAL_CANDIDATE`: found on an official Google page, but entity type, current lifecycle or product identity needs review.
- `REPOSITORY_DEFINED`: useful technical grouping created by this repository; not an official Google product name.
- `PENDING_VERIFICATION`: insufficient evidence or source extraction incomplete.
- `RETIRED_VERIFIED`: official evidence confirms retirement/sunset.
- `IMPLEMENTED_METADATA_ONLY`: metadata/index code exists; no live provider call.
- `INTEGRATION_NOT_CONFIGURED`: credentials or project linkage not configured.
- `LIVE_INTEGRATION_VERIFIED`: only after an actual authenticated integration test, with no secret values committed.

## 8. Security and operational controls

- Never commit OAuth tokens, API keys, service-account JSON, private keys, billing IDs or user data.
- Use least-privilege scopes and IAM roles; document required scopes without storing credentials.
- Make sync opt-in, bounded by timeouts and source allowlists; never trigger network requests on import.
- Preserve raw response metadata and parser version; record failures per source.
- Do not overwrite the last successful snapshot when a refresh fails.
- Keep API version records separate from product records.
- Never describe repository-defined server families as Google's actual internal server fleet.
- Never claim a live deployment, account connection, quota, price or regional availability without direct evidence.

## 9. Definition of done

A source-backed product entry is complete only when:
1. Official source URL and retrieval date are present.
2. Exact display name and entity type are reviewed.
3. Lifecycle and regional/plan availability are checked or marked unknown.
4. Duplicate/alias relationships are reviewed.
5. Layer applicability is explicit.
6. Every applicable package has README, catalog_scope, Python manager, PHP manager and tests.
7. Tests validate schema, paths, provenance, duplicate handling and status semantics.
8. CI has run successfully; local/API tests are not claimed unless executed.
9. No secret or live deployment is implied by metadata scaffolding.

## 10. Current known counts — interpret separately

- Google About products snapshot: 76 `For all`, 27 `For business`, 19 `For developers`, 109 exact-name unique entries across filters, retrieved 2026-12-04. This is not a Google-wide total.
- Google Cloud quick-reference snapshot in this repository: 188 entries in the current catalog snapshot, across 14 repository categories. This is not necessarily 188 standalone commercial products.
- Google Cloud commercial page: Google advertises 150+ products; not an exact enumerated count.
- Google API Discovery: count API/version records from a fresh response; never add this count to product totals.
- Existing global product namespace folders: 129 per current manager contract. These are repository namespaces, not 129 independently verified active Google products.

Reconcile counts only after refreshing sources and matching entities. Keep historical snapshots for auditability.
