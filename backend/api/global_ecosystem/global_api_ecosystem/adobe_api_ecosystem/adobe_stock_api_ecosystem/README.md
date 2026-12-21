# Adobe Stock API

Adobe Stock REST API family for SUPREMESETUHUB.

## Canonical family contents

- `api_contract.json` — 14 documented method/path operations across 10 distinct paths.
- `manager.py` and `manager.php` — contract metadata and readiness managers; they do not make network calls.
- `test/test_contract.py` — offline contract and safety-boundary tests.
- Parent audit: `../adobe_stock_api_endpoint_audit.json`.

## Authentication

Every API request requires `x-api-key` and `x-Product`. IMS bearer-token requirements differ by operation. Search, metadata and category operations can be used without a bearer token; licensing, member and Enterprise report operations require one. The download endpoint uses the token query parameter on the exact URL returned by Adobe, not an Authorization header.

## Safety and access

Adobe Stock API access is restricted to Stock for Enterprise customers and approved Affiliate/program participants, subject to Adobe approval and organization roles. Contributor sales analytics, uploads and contributor content-management endpoints are not included.

Licensing can consume credits or quota. Do not invoke licensing or Enterprise report mutations without authorization and explicit confirmation. Do not automatically retry licensing operations.

## Implementation status

This is a source-attributed contract and offline metadata scaffold, not a live connector. Account entitlement, Developer Console project configuration, credentials, token issuance and live API calls remain unverified. Product-specific HTTP execution is intentionally not wired through the shared Adobe OAuth-only transport because Stock has mixed optional-token, required-token and separate download-host authentication rules.
