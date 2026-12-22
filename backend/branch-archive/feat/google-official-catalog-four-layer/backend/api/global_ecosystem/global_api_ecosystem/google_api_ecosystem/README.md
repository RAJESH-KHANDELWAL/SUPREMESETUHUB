# GOOGLE API ECOSYSTEM

**Parent:** GLOBAL API ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/`

## Responsibility

This layer owns product-specific Google API discovery metadata, verified API contracts, authentication boundaries, SDK/client adapters, transport, request/response normalization, quotas and API-specific errors. It must not duplicate Core product identity or claim a live connection from catalog presence.

## Four-layer architecture

1. **GOOGLE CORE ECOSYSTEM** — canonical product identity, taxonomy, capabilities, contracts and policy.
2. **GOOGLE API ECOSYSTEM** — verified API contracts, authentication boundaries, SDK/client adapters and transport.
3. **GOOGLE ENGINE ECOSYSTEM** — execution, processing and database-engine/runtime operations.
4. **GOOGLE STORAGE ECOSYSTEM** — durable persistence, records, objects, files, snapshots, backups and storage metadata.

The layers share stable product identifiers but retain separate responsibilities. API presence does not imply that an API is enabled, authorized or reachable; likewise, Engine and Storage catalog entries do not imply live execution or persistence.

## Product structure

Each Google product has a corresponding direct child folder named `google_<product_slug>_api_ecosystem/`, matching the Core product slug. Its product-level entry points are `manager.py` and `manager.php`. Preserve existing adapters and supporting files where they are correct; do not create nested product-name or parallel API trees.

## API verification rules

- `VERIFIED_OFFICIAL_API` may be used only after checking current official documentation.
- `NOT_VERIFIED` means a legacy catalog names an API but its current product mapping and contract still require verification.
- `NO_OFFICIAL_API_RECORDED` means no API is recorded; do not invent endpoints, scopes or SDK methods.
- `LIMITED_ACCESS` must describe documented eligibility or access restrictions.
- API existence, project enablement, OAuth authorization and successful live connectivity are separate states.
- Python and PHP managers must expose equivalent metadata. Do not invent methods, scopes, quotas, billing terms or regional eligibility.

## Root responsibilities

- `google_api_ecosystem.py` — provider-level API family and service-group registry.
- `manager.py` — provider-level API catalog entry point.
- `transport.py` — shared HTTP transport safeguards.
- Product folders — product-specific API status and verified adapter boundaries.

## Official references

- [Google Workspace API Explorer](https://workspace-api-explorer.withgoogle.com/)
- [Google Workspace APIs and enablement](https://developers.google.com/workspace/guides/enable-apis)
- [Google API Discovery Service](https://developers.google.com/discovery/v1/getting_started)
- [Google for Developers](https://developers.google.com/)
