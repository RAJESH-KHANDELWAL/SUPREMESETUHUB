# Adobe API Ecosystem

Canonical Adobe API provider integration layer for SUPREMESETUHUB.

## Current selected API-family scope (10; not exhaustive)

| Family | Responsibility | Current catalog |
|---|---|---:|
| PDF Services | Document conversion and PDF operations | 9 |
| Acrobat Sign | Agreements, participants and signing workflows | 26 |
| Adobe Analytics API 2.0 | Analytics reporting, dimensions, metrics and Workspace projects | 7 |
| Firefly Services | Supported generative services | 7 |
| Creative Cloud Assets | Cloud Storage and Collaboration API | 49 |
| Experience Platform | Product- and organization-scoped platform APIs | 10 |
| Commerce | Deployment-specific Adobe Commerce APIs | 13 |
| Video and Frame.io | Frame.io V4 media collaboration APIs | 40 |
| OAuth and Identity | Adobe IMS/OAuth identity boundary | 1 |
| Adobe Stock | Stock asset search, metadata, licensing and Enterprise license-history reports | 14 |
| **Total** | **Ten selected API families** | **176** |

> **Coverage boundary:** These are the ten API families currently selected and represented in this repository. They are **not** a complete inventory of every Adobe API, product API, event, SDK, or service. Adobe's Developer Console API catalogue is dynamic and license/permission-gated; its current catalogue must be re-discovered and reconciled before claiming full Adobe API coverage. See https://developer.adobe.com/developer-console/docs/guides/apis-and-services.

Only these ten documented API-family boundaries belong directly under this API ecosystem. Adobe applications and products are not automatically APIs. Product-only placeholder directories with generic, identical managers are intentionally not treated as supported API integrations.

## Implementation boundary

- Each selected family has a machine-readable `api_contract.json`, Python manager, PHP manager, README, and offline contract test; families with a shared-auth-compatible transport also have a client adapter.
- The shared package provides HTTPS JSON transport, a Python and PHP Adobe IMS OAuth Server-to-Server `client_credentials` token provider with expiry-aware caching, normalized errors, conservative idempotent retries, and pagination. The token provider requires the exact scopes configured in Adobe Developer Console; it does not guess scopes.
- Family clients are currently thin transport adapters. They do **not** yet implement every product-specific operation.
- Family managers read contracts and report readiness metadata; they do not make authenticated Adobe API calls.
- OAuth token exchange and token caching/renewal logic are implemented in Python and PHP and covered by offline mocked tests. Actual token issuance, organization product-profile permissions, and live API access remain unverified until authorized Adobe project credentials and scopes are configured.
- Every catalog is explicitly marked partial. The Cloud Storage and Collaboration API action table has been reconciled against Adobe's current project, folder, file, and brand reference sections. Frame.io's duplicate folder-children record was removed and a documented account-user-role route was added. The 176 entries are documented records, not complete enumeration of every endpoint in every Adobe API reference.

## Official documentation and API discovery

Use Adobe's first-party developer documentation and the Developer Console as the authority for API availability, versions, scopes, quotas, product profiles, regions, and account-specific access:

- Adobe Developer: https://developer.adobe.com/
- Adobe Developer Console API catalog: https://developer.adobe.com/developer-console/docs/guides/apis-and-services
- Acrobat Services: https://developer.adobe.com/document-services/
- Experience Platform APIs: https://developer.adobe.com/experience-platform-apis/
- Frame.io V4: https://developer.adobe.com/frameio/

An API name in the Developer Console is not proof that the current organization is entitled to use it. Adobe notes that some services require a license and may not be addable without the required access.

## Security

- Store client secrets and tokens only in a managed secret store or protected CI environment.
- Use least-privilege scopes and tenant/organization isolation.
- Never commit credentials, log tokens, or expose secrets to browser code.
- Require an official HTTPS base URL and an approved token provider; do not guess hosts.
- Do not automatically retry non-idempotent POST requests.
- Implement product-specific webhook signature verification only from official specifications.

## Status semantics

`ADAPTER_SCAFFOLD` and `OFFICIAL_ENDPOINT_CATALOG_PARTIAL_ACCOUNT_ENTITLEMENT_PENDING` describe repository evidence only. Neither means an Adobe account has issued a token, API access is enabled, a product endpoint has been called, or production readiness has been established.

See `ADOBE_API_IMPLEMENTATION_STATUS.md` for the current evidence matrix, endpoint counts, blockers, and production sign-off criteria.


## Official API catalog expansion

The auditable discovery ledger is `official_api_catalog_inventory.json`. It tracks Adobe-owned catalog surfaces, candidate API families, classification rules, current coverage boundaries, and the next reconciliation steps. Candidate APIs are not counted as verified families until an Adobe-owned API reference is confirmed. Events, Plugins, SDKs, App Builder and Runtime are tracked separately from APIs.


## Adobe Analytics API 2.0

The Analytics API 2.0 family is now represented at `adobe_analytics_api_ecosystem/` with a seven-route partial official contract, Python/PHP metadata managers, transport adapter, and offline contract test. It is included in the ten-family/176-record repository totals. The contract is not a complete Analytics API enumeration and is not live-connected.


## Adobe Stock API

Adobe Stock is represented at `adobe_stock_api_ecosystem/` with a 14-operation contract, Python/PHP metadata managers, and offline contract tests. The operation catalog is based on the reviewed official public Stock API reference pages. Stock's mixed optional/required bearer-token rules and separate download host are not forced into the shared OAuth-only client. The family is not live-connected; Stock for Enterprise or approved Affiliate access, credentials, scopes, and organization roles must be verified before implementation sign-off.


## Current discovery lifecycle notes — 2026-12-21

- The ten additional official API reference surfaces are classified in `official_api_catalog_inventory.json`; they are not ten new top-level families. Seven are additional product API groups, Acrobat Analyzer and Photoshop API v2 are subfamily candidates, and the legacy Lightroom API reached end of life on 2026-07-31. Do not create a new Lightroom integration; use Adobe's Photoshop API v2 migration guidance.
- Acrobat Services sub-API mapping remains pending for PDF Embed, Document Generation, PDF Extract, PDF Accessibility Auto-Tag and PDF Electronic Seal. The current nine PDF Services contract entries do not represent complete coverage of those API products.
- See `official_api_discovery_phase1.md` for the consolidated source-by-source discovery and endpoint integrity review.
