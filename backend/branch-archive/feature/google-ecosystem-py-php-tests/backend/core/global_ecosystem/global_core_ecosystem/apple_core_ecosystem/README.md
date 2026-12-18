# APPLE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/apple_core_ecosystem/`

## Mission

Apple Core is the provider inventory and metadata layer: Apple identity, products, services, platforms, applications, technologies, capabilities, programmes, commerce, business, education, support and lifecycle metadata. It does not perform Apple API calls.

## Canonical structure

- `manager.py` and `manager.php` are the provider-level Python/PHP entry points.
- `official_offerings_inventory.json` is the canonical 15-category, 187-record offering-family catalogue.
- Each offering family is a direct child of this Apple Core root and uses the Google-style name `apple_<offering>_core_ecosystem/`.
- Every official offering family has both `manager.py` and `manager.php`.
- Four offering families reuse existing direct Core packages (App Store Connect, Apple Pay, Sign in with Apple and StoreKit) rather than creating duplicate directories.
- The other 183 offering-family packages are direct siblings under this root.
- `provider_work_map()` exposes Apple → official categories → offering families → direct Core package paths.
- The separate Apple API root is `backend/api/global_ecosystem/global_api_ecosystem/apple_api_ecosystem/`; its 43 documented API/SDK/framework/protocol families are direct children ending in `_api_ecosystem`, each with both manager files.

## Existing Core support and integration packages

The root also retains the narrower integration/domain/support packages, including App Store and distribution, App Store commerce, device management, CloudKit, payments, identity/notifications, shared contracts, security, testing, validation, documentation, orchestration and utilities. These are not extra official offering records unless present in the canonical inventory.

## Layer boundaries

| Layer | Responsibility |
|---|---|
| Apple Core | What Apple offers: provider identity, product/service/app/platform metadata, categories, capability and lifecycle records |
| Apple API | How developers integrate: documented APIs, SDKs, frameworks, protocols, authentication and transport boundaries |
| Storage/Database | Durable data, schemas, migrations and transactions |
| Runtime/Engine | Queues, jobs, retries, scheduling and execution |
| Application/UI | Sessions, consent and product workflows |

Core registration does not prove entitlement, authorization, regional availability, credentials or live connectivity. Managers are catalog-only and report no live connection and zero API calls.
