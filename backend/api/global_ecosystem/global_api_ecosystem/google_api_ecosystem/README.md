# GOOGLE API ECOSYSTEM

**Parent:** GLOBAL API ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/`

## Responsibility
This layer owns product-specific Google API discovery metadata, verified API contracts, authentication boundaries, SDK/client adapters, transport, request/response normalization, quotas and API-specific errors. It must not duplicate Core product identity or claim a live connection from catalog presence.

## Seven-layer responsibility map
1. **CORE** — canonical product identity, taxonomy, offering metadata, contracts and policy.
2. **API** — official API surfaces, versioned API contracts, authentication, SDK/client adapters and transport.
3. **DATABASE** — database-provider and database-specific data access boundaries.
4. **STORAGE** — durable records, objects, files, snapshots, backups and storage metadata.
5. **ENGINE** — execution, processing, dispatch and runtime operations.
6. **SERVER** — hosting, deployment, networking, observability and server operations.
7. **CLOUD** — Google Cloud product catalogue and cloud integration boundary.

These are repository-defined responsibility boundaries, not Google's published internal architecture and not a mandatory linear request sequence. The layers share stable product identifiers but must not copy one another's implementation.

## Product structure
Each Google product has a corresponding direct child folder named `google_<product_slug>_api_ecosystem/`, matching the Core product slug where a verified mapping exists. Its product-level entry points are `manager.py` and `manager.php`. Preserve existing adapters and supporting files where they are correct; do not create nested product-name or parallel API trees.

## Shared API index

Python and PHP read `product_ecosystem_index.json` offline. Keep product IDs,
names, categories and Core links aligned with the Core index. API folder
names are stable transport paths. The index records catalog coverage only.
A product manager may document a verified API without having a live connection.

## Canonical inventory reconciliation
- The current API product catalog contains **129** unique product IDs and **129** unique API package folders.
- Those 129 product IDs match the canonical Google Core `product_ecosystem_index.json` exactly.
- All 129 canonical API package folders exist and contain both `manager.py` and `manager.php`.
- The provider API family registry contains **23** adapter families across **5** service groups; all 23 registered family folders contain `service.py`.
- The API root also contains **25 additional `google_*_api_ecosystem` directories** that are not currently represented in the 129-product canonical catalog. Preserve them; do not count them as canonical products, delete them, or add them to the catalog until their Core product mapping and purpose are verified.
- Current catalog assessment: **109 `NOT_VERIFIED`** and **20 `NO_OFFICIAL_API_RECORDED`**. These are catalog states, not proof that APIs are absent or available. Do not promote a record to `VERIFIED_OFFICIAL_API` without current official documentation review.

## Standalone CI
Run from the repository root:
```bash
php ci_google_api_ecosystem/ci_google_api_ecosystem.php
```
The identical backend copy can also run independently:
```bash
php backend/ci_google_api_ecosystem/ci_google_api_ecosystem.php
```
Both runners execute the Python regression suite, verify mirrored runner parity, lint PHP files under this API root, and validate provider-level Python/PHP status metadata parity. This is offline structural and regression validation; it does not prove live Google connectivity.

## API verification rules
- `VERIFIED_OFFICIAL_API` may be used only after checking current official documentation.
- `NOT_VERIFIED` means a legacy catalog names an API but its current product mapping and contract still require verification.
- `NO_OFFICIAL_API_RECORDED` means no API is recorded; do not invent endpoints, scopes or SDK methods.
- `LIMITED_ACCESS` must describe documented eligibility or access restrictions.
- API existence, project enablement, OAuth authorization and successful live connectivity are separate states.
- Python and PHP managers must expose equivalent metadata where both interfaces are part of the package contract. Do not invent methods, scopes, quotas, billing terms or regional eligibility.

## Root responsibilities
- `google_api_ecosystem.py` — provider-level API family and service-group registry.
- `manager.py` — provider-level API catalog entry point.
- `transport.py` — shared HTTP transport safeguards.
- Product folders — product-specific API status and verified adapter boundaries.

## Google Provider API Ecosystem
- `google_provider_api_ecosystem/` is the provider-level official-data boundary.
- Its only provider facts come from Google's public API Discovery Directory and official Discovery documentation.
- It exposes matching Python and PHP interfaces for normalizing API IDs, names, versions, titles, descriptions, Discovery URLs, documentation URLs and preferred-version flags.
- The Python interface reuses the canonical `official_catalog` parser; it does not maintain a second independent Python parser.
- Directory fetch is explicit and opt-in. Status and import operations are offline.
- Directory presence does not prove API enablement, OAuth authorization, project entitlement or live product API access.
- The Discovery Directory is limited to APIs supported by that service; it is not a complete census of every Google API surface.

## Official references
- [Google Workspace API Explorer](https://workspace-api-explorer.withgoogle.com/)
- [Google Workspace APIs and enablement](https://developers.google.com/workspace/guides/enable-apis)
- [Google API Discovery Service](https://developers.google.com/discovery/v1/getting_started)
- [Google for Developers](https://developers.google.com/)
