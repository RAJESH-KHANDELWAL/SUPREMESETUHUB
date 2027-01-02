# Adobe Stock API

Adobe Stock REST API family for SUPREMESETUHUB.

## Canonical family contents

- `api_contract.json` — 14 documented method/path operations across 10 distinct paths.
- `client.py` and `client.php` — dedicated request clients with per-operation authentication, host validation, safe path substitution, no automatic retries, and redirect protection.
- `manager.py` and `manager.php` — contract metadata and readiness managers; they do not make network calls.
- Offline Adobe Stock client and contract checks run in `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/test_adobe_api_ecosystem/` with the other API families.
- Parent audit: `../adobe_stock_api_endpoint_audit.json`.

## Authentication

Every API request requires `x-api-key` and `x-Product`. IMS bearer-token requirements differ by operation. Search, metadata and category operations can be used without a bearer token; licensing, member and Enterprise report operations require one. The download endpoint uses the token query parameter on the exact URL returned by Adobe, not an Authorization header.

## Safety and access

Adobe Stock API access is restricted to Stock for Enterprise customers and approved Affiliate/program participants, subject to Adobe approval and organization roles. Contributor sales analytics, uploads and contributor content-management endpoints are not included.

Licensing can consume credits or quota. Do not invoke licensing or Enterprise report mutations without authorization and explicit confirmation. Do not automatically retry licensing operations.

## Implementation status

This is a source-attributed contract and dedicated request-client scaffold, not a live-connected integration. Account entitlement, Developer Console project configuration, credentials, token issuance and live API calls remain unverified. Product-specific HTTP execution is intentionally not wired through the shared Adobe OAuth-only transport because Stock has mixed optional-token, required-token and separate download-host authentication rules.


## Client behavior

The clients require `x-api-key` and `x-Product` for ordinary Stock REST calls. They request bearer tokens only for operations marked as required, or when explicitly enabled for optional-token operations. The download operation requires the exact URL returned by Adobe Content/License, adds the token as a query parameter, and sends no Authorization header. Redirects are not followed automatically, and requests are never retried automatically. Supply multipart bytes and the documented multipart content type for similar-image search; use JSON for enterprise license-reference requests.
