# Google API Ecosystem

## Responsibility
API owns documented public Google API surfaces: API identifiers and versions, REST/RPC endpoints, resources, methods, request/response schemas, OAuth scopes, authentication requirements, quotas, errors, client libraries, discovery metadata and deprecation lifecycle.

This is a **repository-defined technical layer**, not Google's private API gateway architecture.

## Owns
- Official API Discovery directory records (API ID + version)
- Discovery documents and endpoint/resource/method metadata
- OAuth 2.0 scopes, authorization prerequisites and IAM permission references
- Request/response schema metadata, pagination, filtering and error models
- Quota/rate-limit references, version support and deprecation notices
- SDK/client-library and transport adapter metadata

## Does not own
Canonical product identity (CORE), execution engines (ENGINE), data-store behavior (DATABASE), storage lifecycle (STORAGE), hosting topology (SERVER), or cloud catalogue ownership/provisioning (CLOUD).

## Folder and file contract
Product-specific API namespaces use `google_<product_slug>_api_ecosystem/`. A product may have no public API; do not create or mark an API as verified from a product name alone.

Root components include `authentication/`, `endpoints/`, `transport.py`, `client.py`, `official_catalog/`, `google_official_data/`, `manager.py`, `manager.php` and tests.

The provider-level API manager validates source metadata and package contracts. The official API directory is `https://discovery.googleapis.com/discovery/v1/apis`; it returns API-version entries, not product totals. The checked-in API directory file explicitly remains pending until the endpoint payload is archived.

## Evidence and status
Preserve raw Discovery payloads, retrieval timestamp, API ID, version, preferred flag, discovery REST URL and documentation link. Do not claim a live API connection merely because metadata exists. Do not interpret API versions as distinct Google products.
