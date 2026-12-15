# GOOGLE EVERYTHING — SCOPE AND COMPLETENESS STANDARD

**Owner:** Google provider ecosystem  
**Snapshot baseline:** 2026-12-04  
**Status:** IMPLEMENTATION STANDARD — inventory is not yet complete  
**Purpose:** Record everything Google officially creates, operates, offers, publishes, distributes, supports, governs, or makes available.

## 1. Scope: “everything Google does”

Include public, documented Google and Google-owned/controlled offerings and activities, including:

1. Consumer products and services: Search, Chrome, Android, Gmail, Maps, YouTube, Photos, Play, shopping, travel, news, communication, accessibility and account services.
2. Business and enterprise products: Workspace, Cloud, Ads, Analytics, Ad Manager, AdMob, AdSense, Business Profile, commerce, customer experience and industry solutions.
3. Developer ecosystem: APIs, API versions, SDKs, client libraries, CLIs, IDEs, frameworks, runtimes, databases, developer consoles, build/deploy tools, extensions, plugins, sample code, documentation portals and developer programs.
4. AI and research: Gemini products, models, model families, APIs, AI Studio, AI platforms, open models, research projects, experimental products and public research tools. Distinguish models, model versions, products, features and experiments.
5. Platforms and operating systems: Android, ChromeOS, Wear OS, Android TV, Android Auto, Google TV, Chrome, Cast and other documented platforms.
6. Devices and hardware: Pixel, Nest, Fitbit, Chromecast/Google TV devices, Pixel accessories, enterprise/education devices, security keys and other Google-branded or Google-designed hardware. Distinguish Google-made devices from third-party partner devices.
7. Cloud and infrastructure: compute, containers, serverless, storage, databases, networking, security, observability, AI/ML, analytics, integration, migration, management, distributed cloud, data centers and edge offerings.
8. Advertising and measurement: Google Ads campaign types and products, AdSense, AdMob, Ad Manager, Marketing Platform, Analytics, Tag Manager, Merchant Center, measurement, attribution and related APIs.
9. Maps, geospatial and mobility: Maps Platform APIs/SDKs, Places, Routes, Navigation, Earth, Street View, geospatial datasets, Waze and mobility services.
10. Education, health and public-interest offerings: Google for Education, learning tools, health-related Google offerings, crisis response, accessibility, nonprofit programs and public-sector offerings.
11. Commerce, identity and payments: Google Play distribution, Google Pay, Wallet, identity/authentication, subscriptions, billing, payments, commerce and account services.
12. Support and operations: official Help Centers, support channels, status dashboards, trust and safety, account recovery, security, privacy controls, data export/deletion, transparency reporting, service terms, policies, regional availability and service lifecycle notices.
13. Programs and ecosystem services: partner programs, certification, training, developer communities, startup programs, credits, grants, events, labs, beta/preview programs and published partner marketplaces.
14. Third-party marketplace offerings: include as a separate entity class when Google hosts, lists, distributes, certifies, bills for, or makes them available through a Google-operated marketplace/platform. Attribute publisher/owner as third party; never relabel as Google-owned.
15. Discontinued and historical offerings: retain when official sources document them; mark sunset, retired, deprecated, renamed, merged or unavailable. Do not present them as active.

## 2. What “everything” does not mean

- Do not scrape or enumerate all third-party websites merely linked from Google.
- Do not classify every feature, plan, price, SKU, region, help article, API method, model checkpoint, research paper or documentation page as a standalone product.
- Do not infer confidential internal systems, unpublished infrastructure, employee-only tools, private operational procedures or undocumented Google internals.
- Do not invent capabilities, dependencies, counts, product names, status or technical architecture.
- Do not combine Google-owned products and marketplace partner products into one ownership class.

## 3. Canonical entity types

Every source record must carry exactly one primary entity type from this controlled vocabulary; optional secondary types may be recorded separately:

- product
- service
- platform
- application
- operating_system
- device_hardware
- api
- api_version
- sdk
- library
- developer_tool
- cli_tool
- framework
- runtime
- model
- model_version
- dataset
- feature
- program
- certification
- training
- support_service
- policy
- marketplace
- marketplace_listing
- subscription_plan
- billing_or_payment_service
- advertising_solution
- research_project
- experiment
- documentation_resource
- status_or_trust_service
- partner_solution

Keep separate counts for each type. API versions, features, SKUs, editions, plans, docs and marketplace listings must never inflate the product count.

## 4. Source authority and ownership

Use Google-controlled domains and official Google repositories as primary evidence. Record publisher/owner separately from hosting/distribution channel. Third-party listings remain third-party. Where an Alphabet subsidiary or separately operated company is involved, record the exact publisher entity rather than assuming every product is owned by Google LLC.

Source families are overlapping views. Keep one source snapshot per source and one canonical normalized entity registry. Never add source counts together. Match by stable official IDs and canonical URLs; names alone are not sufficient.

## 5. Required record fields

Every canonical entity must include:
- canonical_id (stable repository ID; never derived solely from display name)
- official_name
- entity_type
- publisher_or_owner
- Google_relationship (owned, operated, distributed, hosted, partner, linked_only, unknown)
- official_homepage_url
- official_documentation_urls[]
- source_ids[]
- source_record_ids[]
- first_seen_at / last_verified_at
- lifecycle_status (active, preview, beta, deprecated, sunset, retired, renamed, region_limited, restricted, unknown)
- availability_regions[] when officially documented
- audience[] (consumer, business, enterprise, developer, education, public_sector, partner)
- category_tags[]
- layer_mappings[] with mapping rationale and evidence
- confidence and verification_status
- notes for ambiguity, duplication, redirects and successor products

## 6. Required flat folder contract

Each applicable product/service has one direct folder under the relevant layer root. No directories may exist inside an individual product folder. All package contents are files.

Minimum package:

```text
google_<offering>_<layer>_ecosystem/
  README.md
  official_metadata.json
  source_evidence.json
  lifecycle_status.json
  capabilities.json
  dependencies.json
  api_references.json
  availability.json
  manager.py
  manager.php
  test_manager.py
  test.py
```

Only include a file when its schema and meaning are defined. Missing/unsupported values must be explicit (for example, null plus a reason), not fabricated. The two manager files must be safe metadata/catalogue managers unless a separately authorized live integration exists. Never embed credentials.

## 7. Layer mapping rules

The seven layers are repository-defined, not a Google-published internal architecture:

- CORE: canonical identity, metadata, policy, capabilities, lifecycle and provider contracts.
- API: published APIs, API versions, SDK-facing interfaces, auth requirements, quotas and error contracts.
- DATABASE: documented database products, data models and query/data-management capabilities.
- STORAGE: documented object, file, block, backup, archive and storage products/capabilities.
- ENGINE: documented compute, execution, processing, orchestration and runtime capabilities.
- SERVER: documented hosting, server, networking, deployment, edge and infrastructure services.
- CLOUD: Google Cloud product/service catalogue and Cloud-specific product integration.

Map only where the official source supports it. One canonical entity can map to multiple applicable layers, but the master entity exists once. Do not force every offering into every layer just to equalize counts.

## 8. Completeness gates (no premature “100%”)

A source family is complete only when its official pages/endpoints have been fully traversed, pagination handled, redirects recorded, extraction errors reported and a dated raw/normalized snapshot saved.

The master inventory is complete only when:
1. Every in-scope source family is registered with an owner and retrieval method.
2. Every registered source has a successful dated snapshot or an explicit blocked/unavailable status and remediation.
3. Every extracted record has a classified entity type and ownership relationship.
4. Duplicate candidates are resolved or explicitly marked unresolved.
5. Every official record is reconciled to zero or more applicable layer mappings.
6. Missing and unsupported repository folders are reported.
7. All applicable folders meet the flat package contract.
8. Automated tests pass for source coverage, record uniqueness, mapping validity, flatness, required files, JSON schema, Python and PHP syntax.
9. The audit states exact scope, retrieval time, excluded categories and known limitations.

Until all gates pass, status must remain PARTIAL / NOT FINAL.

## 9. Current first-party source families

Start with the registry in `official_source_registry.json`. Important public sources include:

- https://about.google/products/
- https://cloud.google.com/products
- https://docs.cloud.google.com/docs/product-list
- https://developers.google.com/products
- https://developers.google.com/workspace/products
- https://discovery.googleapis.com/discovery/v1/apis
- https://developers.google.com/maps/apis-by-platform
- https://firebase.google.com/docs
- https://ai.google/products/
- https://ai.google/build/
- https://workspace.google.com/intl/en_in/features/
- https://policies.google.com/terms/service-specific
- https://edu.google.com/get-products/

This is a source-family starting point, not an exhaustive proof. Add product-family official sources discovered during the crawl.

## 10. Current status

The existing repository has uneven folder counts, nested directories inside some product packages, placeholder packages and a Cloud category-first structure. It is not 100% complete and does not yet satisfy the requested flat per-offering folder contract. The audit and source registry are the foundation for evidence-driven remediation; they are not a declaration of completion.
