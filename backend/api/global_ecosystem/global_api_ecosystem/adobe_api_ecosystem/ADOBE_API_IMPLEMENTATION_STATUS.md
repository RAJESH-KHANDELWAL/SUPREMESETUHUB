# Adobe API Ecosystem — Implementation and Verification Status

Review date: 2026-12-21  
Repository ref: `main`

## Verified public-documentation and repository baseline

- Selected API families represented in this repository: **10/10**; this is a repository scope count, **not** an exhaustive inventory of all Adobe APIs.
- Machine-readable family contracts: **10/10**.
- Family Python managers: **10/10**; family-specific Python request clients/adapters: **10/10** (Stock uses its dedicated mixed-auth client).
- Family PHP managers: **10/10**.
- Family offline contract test files: **10/10**; Stock Python and PHP client-policy tests are now included in the existing Adobe test discovery runners; execution awaits the queued GitHub Actions run.
- Endpoint catalog entries currently recorded: **176 total** across ten family contracts.
- Endpoint catalog audit classification: **PARTIAL_NOT_FULL_REFERENCE_ENUMERATION** for every family.
- Public Adobe documentation references for the selected families: **10/10**.
- Exhaustive inventory of all Adobe Developer Console APIs, Events, SDKs and services: **NOT VERIFIED**; Adobe's catalogue is dynamic and license/permission-gated (https://developer.adobe.com/developer-console/docs/guides/apis-and-services).
- Adobe account entitlements and product profiles verified: **0/10**.
- Authenticated live API smoke tests: **0/10**.
- Production API connections verified: **0/10**.

## Current endpoint catalog counts

| Adobe API family | Entries |
|---|---:|
| Acrobat Sign API | 26 |
| Adobe Commerce API | 13 |
| Creative Cloud Assets / Cloud Storage and Collaboration API | 49 |
| Experience Platform APIs | 10 |
| Firefly Services API | 7 |
| Adobe OAuth / Identity | 1 |
| PDF Services API | 9 |
| Frame.io V4 API | 40 |
| Adobe Analytics API 2.0 | 7 |
| Adobe Stock API | 14 |
| **Total** | **176** |

The Cloud Storage and Collaboration API project/folder/file/brand action table has been reconciled against Adobe's current reference. One duplicate Frame.io folder-children record was removed and a documented account-user-role endpoint was added. The overall catalogs remain partial: the Adobe API family references contain substantially more operations and service-specific sub-APIs than the currently enumerated records. In addition, the ten families listed here are the repository's selected scope only; they must not be represented as the complete Adobe API inventory. Adobe's Developer Console catalogue also lists APIs, Events, Plugins and SDKs, is updated regularly, and may restrict access based on license or permissions. API families may expose multiple products, versions, regions, deployment types, scopes, and API surfaces. Each contract retains its own source URL and audit metadata.

## Layer implementation status

- Shared HTTPS JSON transport, safe relative-path validation, Python/PHP token-provider interface, normalized transport/auth/rate-limit errors, conservative retry policy, and pagination helper: **implemented as reusable infrastructure**.
- Adobe IMS OAuth Server-to-Server `client_credentials` exchange, form-encoded scope submission, bearer-token response validation, expiry-aware caching, and automatic token reacquisition: **implemented in Python and PHP; offline mocked tests added**.
- Most existing family client classes remain thin transport adapters; Adobe Stock now has a contract-driven request client with per-operation authentication and host handling. Other product-specific operation coverage remains partial.
- Family managers: **contract readers and readiness metadata**, not live API clients.
- OAuth: **token exchange and expiry-aware caching implemented for Server-to-Server client_credentials**. Adobe does not issue a refresh token for this grant; the provider requests a new access token when the cached token approaches expiry. Actual Adobe token issuance, user authorization-code flow, account scopes and product-profile permissions remain unverified.
- Secrets: no client secrets or access tokens are committed to this repository.
- Offline contract tests: validate structure, source traceability, readiness truthfulness, shared transport behavior, and mocked OAuth token caching/expiry in Python and PHP; they do not prove Adobe account access or a real IMS token exchange.

## Selected API-family public documentation findings

1. **Adobe Analytics API 2.0** — seven documented route records currently cover Discovery, Dimensions, Metrics, Reporting, and Projects. The contract is partial; product-profile permissions and account access remain unverified.
2. **PDF Services** — official API reference and getting-started guidance recorded. Credentials, product access, quotas, and supported operations must be checked for the intended project.
3. **Acrobat Sign** — REST API reference recorded. Discover the account-specific API access point and verify account permissions before use.
4. **Firefly Services** — official API reference and OAuth setup guidance recorded. Product assignment, scopes, and service quotas are account/project-specific.
5. **Creative Cloud Assets** — current Cloud Storage and Collaboration API reference recorded. Do not treat legacy Creative Cloud Libraries as equivalent to the current API.
6. **Experience Platform** — official API reference index recorded. Its component APIs have distinct paths, permissions, scopes, and sometimes separate authentication guidance.
7. **Adobe Commerce** — official API reference recorded. PaaS/on-premises and Commerce as a Cloud Service have materially different endpoint and authentication models; deployment must be identified first.
8. **Frame.io V4** — official V4 documentation recorded. A provisioned V4 account and appropriate Adobe Admin Console configuration are required; legacy Frame.io API access is not proof of V4 access.
9. **Adobe OAuth / Identity** — official IMS/OAuth guidance recorded. Supported credential type, scopes, and product-profile permissions depend on the Developer Console project and target API.

## Required evidence before production-ready sign-off

For each family, an authorized administrator must verify in Adobe Developer Console/Admin Console:

- API availability for the actual organization/subscription and ability to add the API to the intended project.
- Product profile, organization/tenant identifiers, credential type, required scopes, quotas, region, and deployment variant.
- Successful token issuance using the selected supported grant.
- Successful product-specific sandbox or approved read-only smoke test.
- Error handling, authorization boundaries, audit logging, secret redaction, rate-limit behavior, and webhook signature validation where applicable.

Never paste client secrets or access tokens into chat, source code, logs, or committed configuration. Supply credentials only through an approved secret manager or protected CI environment.

## Sign-off decision

**Repository contract baseline: documented and testable, not fully implemented.**  
**Public endpoint catalog: 176 recorded entries across ten selected families, partial reference coverage.**  
**Live Adobe integration / account readiness: NOT VERIFIED.**

Do not label this ecosystem 100% production-complete until the endpoint references have been fully reconciled for the selected scope, product-specific operations and supported authentication flows are implemented, and authenticated tests pass with the user's authorized Adobe project credentials.


## Contract consistency audit — 2026-12-19

Historical audit note (2026-12-19, before Adobe Analytics and Stock were added): the nine family `api_contract.json` files were independently parsed from `main`:

- Declared endpoint counts match the actual array lengths in all **9/9** contracts.
- All **162/162** recorded endpoint entries contain a source URL.
- All **162/162** entries currently carry `verified_against_official_docs: true`; this is repository metadata and is not a substitute for a fresh operation-by-operation live documentation review.
- No duplicate operation keys were found when method, path, deployment variant, and base URL/base URL pattern are considered together. Repeated method/path pairs in Commerce and Firefly correspond to separate deployment/host or operation contexts.
- Source hosts are first-party Adobe documentation hosts: `developer.adobe.com`, `experienceleague.adobe.com`, and `developer.frame.io`.

### Experience Platform catalogue distinction

The separate `official_api_reference_catalog.py` and `.php` snapshots list **26 Experience Platform API names**. These are service/API-family names, not 26 enumerated REST endpoint operations. The Experience Platform family contract currently contains **10 endpoint records**. Keep these two measures separate; neither represents full Adobe API coverage.

### Audit decision

The contract files are internally count-consistent and source-attributed. This audit does **not** certify that every URL is current, that every endpoint is exhaustive, that every API operation is implemented, or that any Adobe account can authenticate. The partial-catalog and not-live-tested sign-off above remains unchanged.


## OAuth implementation update — 2026-12-19

- Python provider: `shared/auth.py`, class `AdobeOAuthServerToServerTokenProvider`.
- PHP provider: `shared/auth.php`, class `Adobe\\Shared\\AdobeOAuthServerToServerTokenProvider`.
- Grant: OAuth Server-to-Server `client_credentials`; official IMS token URL is fixed to `https://ims-na1.adobelogin.com/ims/token/v3`.
- Required configuration: `ADOBE_CLIENT_ID`, `ADOBE_CLIENT_SECRET`, and `ADOBE_SCOPES`. Scopes must be copied from the actual Developer Console credential and are never inferred by the code.
- Tokens are cached until the configured expiry safety window and then reacquired; this grant does not use a refresh token.
- Python and PHP tests use mocked token responses and do not send credentials to Adobe.
- Remaining blocker: no actual Adobe credential, scope set, product profile, or organization entitlement has been supplied through a protected secret store, so live token issuance and API calls remain **NOT VERIFIED**.


## Official API catalog expansion — 2026-12-20

**Workstream 1 started: Adobe-owned API discovery and catalog reconciliation.** Added `official_api_catalog_inventory.json` as the auditable discovery ledger. It records Adobe's official API directory, Developer Console availability guide, Creative Cloud developer platform, and service-classification guidance. It explicitly separates APIs from Events, Plugins, SDKs, App Builder and Runtime; these must not be mixed into the API count.

The discovery pass also records additional API candidates surfaced by Adobe's own developer properties (including Analytics API and Creative Cloud API/SDK surfaces). Analytics was initially tracked as a candidate and has since been confirmed from its API 2.0 reference and added as the ninth selected family. Other Creative Cloud API/SDK surfaces remain candidates requiring separate API-reference confirmation. The selected-family catalog is partial. No claim of exhaustive Adobe API coverage is made.

**Next:** review every official directory entry, resolve each candidate to an Adobe-owned API reference, enumerate documented operations and authentication requirements, then reconcile missing families and endpoint records in both Python and PHP catalogs. Account/license availability remains unverified until checked in the authorized Adobe Developer Console.


## Adobe Analytics API 2.0 discovery verification — 2026-12-20

- Confirmed an additional Adobe-owned API family from the official API reference: https://developer.adobe.com/analytics-apis/docs/2.0/.
- Adobe's endpoint guide lists distinct API groups including Annotations, Calculated Metrics, Classifications, Cloud Locations, Data Feeds, Data Repair, Data Sources, Data Warehouse, Dimensions, Discovery, Projects, Reporting and Report Suites: https://developer.adobe.com/analytics-apis/docs/2.0/guides/endpoints/.
- Authentication documentation supports OAuth User and OAuth Server-to-Server, with access governed by Adobe Analytics product-profile permissions: https://developer.adobe.com/analytics-apis/docs/2.0/guides/oauth.
- **Lifecycle correction:** Adobe Analytics API 1.4 and WSSE authentication were shut down on 2026-08-31. Only the current 2.0 API is in scope for new integration work. See https://experienceleague.adobe.com/docs/analytics/release-notes/latest.html?lang=en.
- Inventory classification: **OFFICIAL_REST_API_FAMILY_CONFIRMED**. Integration status: **PARTIAL CONTRACT SCAFFOLD CREATED**. The Analytics contract, Python/PHP metadata managers, adapter, README and offline tests are now included in the ten-family/176-record totals.
- This discovery does not verify the user's Adobe Analytics license, product profile, OAuth credentials, or live API access.


## Adobe Analytics API 2.0 implementation — 2026-12-20

- Added `adobe_analytics_api_ecosystem/` with contract, README, Python transport adapter, Python and PHP metadata managers, and offline Python contract tests.
- Seven route records are sourced from Adobe's official 2.0 guides: Discovery, Dimensions (list/item), Metrics (list), Reporting (POST /reports), and Projects (list/item). This is a partial reference catalog, not a complete API enumeration.
- Registered the family in both provider-level Python and PHP managers, the entitlement matrix, ecosystem metadata, README, and official discovery inventory.
- Repository selected scope is now **9 families / 162 endpoint records** (155 previous + 7 Analytics). All nine families remain partial; account entitlement, product profiles, live authentication and production connectivity remain unverified.
- Analytics-specific routing uses the Discovery endpoint for Global Company ID and company-scoped routes under `https://analytics.adobe.io/api/{GLOBAL_COMPANY_ID}`. OAuth User or OAuth Server-to-Server is selected per Developer Console project. Reporting permissions require Report Suites, Metrics and Dimensions at minimum.
- Analytics API 1.4 retirement applies to reporting and administration APIs; data collection APIs are separate. New integration work here targets API 2.0 only.


## Expanded official API discovery pass — 2026-12-20

A further public-documentation pass confirmed ten additional Adobe-owned API reference surfaces that are not yet represented as separate selected family contracts. This is a discovery update, **not** an exhaustive Adobe API inventory and not a claim that all ten must become separate top-level families. Some may be subfamilies, product-specific APIs, experimental APIs, or overlap with existing contracts.

| Newly confirmed official API reference | Classification work still required |
|---|---|
| Marketo Engage APIs | Separate REST, SOAP, JavaScript and User Management surfaces; verify identity-specific constraints. |
| Journey Optimizer APIs | Enumerate endpoint groups and permissions. |
| Journey Optimizer B2B APIs | Distinguish Adobe-hosted Content Assets APIs from External Actions APIs implemented by an integration partner. |
| Experience Manager as a Cloud Service APIs | Enumerate OpenAPI groups and mark experimental endpoints. |
| Customer Journey Analytics APIs | Keep distinct from traditional Adobe Analytics API 2.0. |
| Workfront Platform APIs | Split Workflow, Planning, Intake, webhook and review/approval surfaces. |
| Workfront Fusion APIs | Mark experimental and track incremental release status. |
| Acrobat Analyzer REST API | Record regional hosts and resolve base URI behavior. |
| Photoshop API (Firefly Services) | Reconcile API v2 with existing Firefly Services family to avoid double counting. |
| Lightroom API | Historical candidate only; Adobe announced end of life on 2026-07-31. Do not create a new integration; migrate to Photoshop API v2. |

Adobe also documents multiple Acrobat Services API surfaces: PDF Services, PDF Embed, Document Generation, PDF Extract, PDF Accessibility Auto-Tag and PDF Electronic Seal. These must be represented in the sub-API inventory and mapped to the existing PDF Services contract before deciding whether any deserve separate top-level family status.

The Creative Cloud Developer Platform also lists extensibility for Photoshop, InDesign, Premiere Pro, Lightroom Services, Lightroom Classic, After Effects, Illustrator, Bridge, Animate and Audition. This list mixes APIs, SDKs, plugins, scripting and events. **Do not count each application as a REST API family without an API-specific official reference.**

### Official source references

- Adobe APIs directory: https://developer.adobe.com/apis
- Developer Console availability and license gating: https://developer.adobe.com/developer-console/docs/guides/apis-and-services
- Marketo Engage: https://developer.adobe.com/marketo-apis/
- Journey Optimizer: https://developer.adobe.com/journey-optimizer-apis/
- Journey Optimizer B2B: https://developer.adobe.com/journey-optimizer-b2b-apis/
- Experience Manager: https://developer.adobe.com/experience-cloud/experience-manager-apis/
- Customer Journey Analytics: https://developer.adobe.com/cja-apis/docs/
- Workfront Platform: https://developer.adobe.com/workfront-apis/
- Workfront Fusion: https://developer.adobe.com/workfront-fusion-apis/
- Acrobat Analyzer: https://developer.adobe.com/acrobat-sign/docs/overview/developer_guide/analyzer
- Photoshop API: https://developer.adobe.com/firefly-services/docs/photoshop/
- Lightroom API end-of-life notice: https://developer.adobe.com/firefly-services/docs/lightroom/getting-started/deprecation-announcement/
- Acrobat Services API overview: https://developer.adobe.com/document-services/docs/overview/
- Creative Cloud developer platform: https://developer.adobe.com/creative-cloud/

### Updated discovery decision

- Existing selected repository families: **9** (unchanged).
- Existing endpoint records: **162** (unchanged; no new endpoint contracts added in this discovery-only update).
- Additional official API reference surfaces confirmed in this pass: **10**, pending canonical family/subfamily classification and integration.
- Full official Adobe API discovery: **INCOMPLETE**; the dynamic Adobe API directory and account-gated Developer Console catalogue have not been exhaustively reconciled.
- Adobe account entitlements, live token issuance and live API connectivity: **NOT VERIFIED**.

Next implementation work: resolve family boundaries, enumerate all official operations for the confirmed candidates, expand PDF sub-API coverage, and update Python/PHP catalogs from a single source of truth. Do not change the 9-family or 162-endpoint counts until endpoint contracts are actually added and validated.


## Adobe Stock API discovery verification — 2026-12-20

- Confirmed Adobe Stock as an additional Adobe-owned REST API reference: https://developer.adobe.com/stock/docs/api/.
- The official API reference documents the REST namespace `https://stock.adobe.io/Rest` and the Search/Files, Files, Search/CategoryTree, Content/Info, Content/License, Member/Profile and Member/LicenseHistory operations: https://developer.adobe.com/stock/docs/api/.
- Adobe separately documents Enterprise License History Report CSV operations: https://developer.adobe.com/stock/docs/api/license-history-report-csv-api.
- Authentication differs by operation: API key and product-identification headers are required; Search may be called without a bearer token, while licensing and license-history operations require an Adobe IMS bearer token. Do not assume the existing generic OAuth provider alone proves Stock access: https://developer.adobe.com/stock/docs/getting-started/03-api-authentication.
- **Availability restriction:** Adobe states that from November 2024 the Stock API is available to Stock for Enterprise customers and approved Adobe Affiliates; licensing/API access and integration changes may require the relevant program or account approval: https://developer.adobe.com/stock/docs/getting-started/ and https://developer.adobe.com/stock/docs/faq/stock-api-business-faq.
- Inventory action: added Adobe Stock as the eleventh confirmed additional API reference surface in `official_api_catalog_inventory.json`. The previous ten confirmed references remain unchanged.
- No Adobe Stock family contract or endpoint records were added in this discovery-only step. The selected implementation baseline remains **9 families / 162 partial endpoint records** until the Stock API operations are fully enumerated, validated and assigned a canonical family boundary.
- Adobe Stock entitlement, approved affiliate/enterprise status, credentials and live API calls remain **NOT VERIFIED**.


## Adobe Stock API public endpoint audit — 2026-12-21

- Completed an operation-level review of Adobe's public Stock API reference, including Search/Files, Files metadata, CategoryTree, Content/Info, Content/License, Member/Profile, legacy Member/LicenseHistory, licensed-file Download, and Enterprise License History Report CSV.
- Audit artifact: `adobe_stock_api_endpoint_audit.json`.
- Verified inventory: **14 documented method/path operations across 10 distinct API paths** (GET 10, POST 3, DELETE 1). Search/Files supports GET and POST (POST only for uploaded similar-image search); Content/License supports GET and POST (POST for enterprise license references).
- The legacy Member/LicenseHistory endpoint is retained and marked legacy; Adobe recommends the CSV API for larger exports.
- The licensed-file Download route uses the exact URL returned by Content/License; its access token is a query parameter and must not be sent as an Authorization header.
- The Enterprise Report CSV surface is organization-admin/Enterprise gated; it has a maximum five-year date range, one active job per organization, and seven-day job/result visibility.
- Authentication requirements are operation-specific: `x-api-key` and `x-Product` identify the integration; licensing and report operations require an IMS bearer token; search, metadata and CategoryTree can be used without bearer authentication for their non-entitlement features.
- Adobe's current access gate remains applicable: Stock for Enterprise or approved Affiliate/program access, with required organization role/approval. See https://developer.adobe.com/stock/docs/getting-started/.
- **Audit result:** public-documentation endpoint enumeration for the reviewed Adobe Stock reference surfaces is complete. This does not establish private/undocumented API coverage, the user's eligibility, credentials, token issuance, or live API connectivity. No API request was sent and no asset was licensed or purchased.
- **Next implementation step:** create the canonical Adobe Stock family contract, Python/PHP manager/adapter and offline contract tests from this audited operation inventory, preserving operation-specific auth and non-retryable licensing semantics.


## Adobe Stock API family integration — 2026-12-21

- Added `adobe_stock_api_ecosystem/` using the existing Adobe family folder convention: `api_contract.json`, `manager.py`, `manager.php`, `README.md`, `__init__.py`, and `test/test_contract.py`.
- Contract registered 14 documented method/path operations across 10 distinct paths. Method breakdown: GET 10, POST 3, DELETE 1. The audit source remains `adobe_stock_api_endpoint_audit.json`.
- Registered Adobe Stock as the tenth selected family in `adobe_api_ecosystem.py` and `official_api_catalog_inventory.json`. Selected-scope totals are now **10 families / 176 endpoint records** (162 existing + 14 Stock).
- Authentication boundaries are recorded per operation: required `x-api-key` and `x-Product`; bearer token optional for search/metadata/category operations and required for licensing/member/Enterprise report operations; download uses the token query parameter on Adobe's returned download URL.
- The family managers are metadata/readiness managers only. The shared Adobe transport requires a bearer token on every call and assumes one host, so it is not incorrectly reused for Stock's mixed-token and separate download-host behavior.
- Offline tests are authored for count, source attribution, method breakdown, authentication boundaries and no-auto-retry safeguards. They have **not yet been executed in GitHub Actions or a local runtime**.
- Account entitlement, Developer Console product availability, credentials, token issuance and live Stock API access remain **NOT VERIFIED**. No licensing/purchase/report mutation or live request was performed.


## Adobe Stock API client and count reconciliation — 2026-12-21

- Independently fetched all ten family contracts from `main`; each declared endpoint count matches its actual array length and each operation record has a source URL. Sum: **176 records** (9 + 26 + 7 + 7 + 49 + 10 + 13 + 40 + 1 + 14).
- Added dedicated `adobe_stock_api_ecosystem/client.py` and `client.php`. Stock does not reuse the shared OAuth-only transport because its search/metadata calls can omit bearer auth, licensing/member/report operations require it, and downloads use a separate host with a token query parameter.
- Both clients enforce the operation catalog, required `x-api-key` and `x-Product` headers, per-operation bearer-token rules, safe path substitution and Stock host allowlisting. The download operation requires the exact Adobe-returned HTTPS download URL, sends the token as a query parameter and does not send an Authorization header.
- Both clients disable automatic redirects and automatic retries. This prevents accidental credential forwarding and blind repetition of licensing or report mutations. No API request is sent by creating or testing these clients.
- Added offline Python client tests and a PHP client contract test. Existing Adobe CI test discovery recursively includes `test_*.py` and `test_contract.php`, so the new tests are part of the normal Adobe CI suites.
- The current Adobe master CI run for the preceding commit was observed queued/pending because no runner had started the job. The new commit triggers the same workflow; test results must be checked after GitHub assigns a runner.
- Account entitlement, Developer Console product access, credentials, scopes, live token issuance and live Stock API access remain **NOT VERIFIED**.

10. **Adobe Stock API** — 14 documented method/path operations across 10 paths. A dedicated Python/PHP request-client layer handles optional versus required bearer tokens, the separate download host, exact Adobe-returned download URLs, no automatic retries, and no automatic redirects. Contract tests and mocked client-policy tests are included; the GitHub Actions run is pending.


## Latest repository and CI verification — 2026-12-21 09:14 IST

- Current repository `main` HEAD at review time: `796dfabc29bf50bf19cd5f8997733ea2b97b6308` ("Mirror corrected backend WiFi workflow paths"). The Adobe Stock client files and Adobe provider Python/PHP managers are present at this HEAD.
- Adobe Master CI workflow is active and includes `workflow_dispatch`, plus push path filters for the Adobe API ecosystem, Adobe test trees and mirrored Adobe CI trees.
- Existing Adobe Master CI run `50719710275` is **in progress**, but it targets older commit `1c6f6f6634fbb1150b2847e72af18f3a90085a23`, not the current `main` HEAD. Its single validation job had only completed job setup; checkout was in progress at the time of inspection. No Python or PHP test result is available from that run yet.
- The current `main` HEAD has no Adobe Master CI run associated with its push event; the latest push changed only the backend WiFi workflow path, outside the Adobe workflow path filters. This status-file update is intended to trigger a fresh Adobe Master CI run on the current `main` HEAD.
- Do not interpret the 10-family / 176-entry catalog as exhaustive Adobe API coverage. All ten selected family catalogs remain partial. Account entitlements, authenticated live API smoke tests and production connectivity remain unverified (0/10).
- Next sign-off gate: the fresh run on the current `main` HEAD must complete all Python, PHP and root/backend parity steps successfully. Then continue official API discovery and operation-level reconciliation for the additional confirmed API surfaces already listed in `official_api_catalog_inventory.json`.


## Current inventory reconciliation — 2026-12-21

- Reconciled the discovery ledger after Adobe Stock was integrated as a selected family.
- Selected implementation scope remains **10 families / 176 documented method-path records** (partial reference catalog).
- The confirmed additional reference list contains **10 total surfaces: 9 pending endpoint/subfamily review and 1 end-of-life surface (Lightroom)**. Adobe Stock is already integrated and is not in this pending list.
- This correction fixes the prior stale count of 11, which incorrectly retained Adobe Stock after integration.
- The remaining ten references still require API-family/subfamily classification and operation-level audit; this is not a claim that all ten should become separate top-level families.
- Adobe account entitlements, credentials, product profiles, live token issuance and live API connectivity remain **NOT VERIFIED**.
- Latest main HEAD at this review: `751fe4ce582a9fbcd22211ed4617fe77318c6e9c`. The latest push workflow visible during review is the Backend WiFi workflow, not Adobe API CI; it must not be used as Adobe API test evidence.


## Consolidated audit update — 2026-12-21

The current consolidated discovery review is recorded in `official_api_discovery_phase1.md`. It supersedes earlier phase-one statements that described nine families / 162 entries or treated Adobe Stock as pending.

- Current selected scope: **10 families / 176 method-path records**, all partial.
- The ten additional official reference surfaces are classified: seven additional product API groups, Acrobat Analyzer and Photoshop API v2 as subfamily candidates, and Lightroom as end-of-life (2026-07-31). They are not ten new top-level families.
- Adobe Acrobat Services needs explicit sub-API mapping for PDF Embed, Document Generation, PDF Extract, PDF Accessibility Auto-Tag and PDF Electronic Seal; the existing nine-entry PDF Services catalog is not complete coverage of these products.
- Contract integrity review confirmed endpoint counts and method/path presence. Experience Platform sources on `experienceleague.adobe.com` and Frame.io source on `developer.frame.io` are official documentation hosts. Commerce repeated paths represent deployment/service variants; Firefly repeated status path represents different Photoshop operation contexts, not records to blindly delete.
- Adobe Experience Platform includes deprecated Data Access records that remain flagged as deprecated.
- Adobe account entitlements: **0/10 verified**; product profiles: **0/10 verified**; live connections: **0/10 verified**; live requests during this audit: **0**.
- Most non-Stock family clients remain thin metadata/transport scaffolds. Contract presence is not full operation implementation or production readiness.
- Latest main commit `de771f92b2bdf5ed7e29a71ce82d926b0328e803` has Adobe CI pending with no job assigned at review time. The prior passing Adobe CI run `50723278151` tested `3e405266b39cfabffaa800ba486acf6717a16cee`; compare confirms only Adobe API inventory/status docs changed in this directory since that tested code revision.


## Superseding consolidated audit — 2026-12-21 (current main snapshot)

This section supersedes conflicting historical discovery counts and lifecycle notes above. Earlier dated sections are retained as project history, not as the current state.

- Latest audited `main` snapshot before this status update: `2b29574269bbba61a92a9bbc8320f7d9d4c52692`. The status update itself creates a newer commit.
- Selected family contracts: **10/10**; recorded endpoint entries: **176**; each family audit count matches its contract array and each family is explicitly partial.
- Family endpoint counts: Acrobat Sign 26; Analytics 2.0 7; Commerce 13; Creative Cloud Assets 49; Experience Platform 10; Firefly Services 7; OAuth/Identity 1; PDF Services 9; Frame.io V4 40; Stock 14.
- Endpoint record integrity: all 176 records have method, path, source URL and `verified_against_official_docs: true` metadata. This metadata is not independent proof of complete or current API coverage.
- Official source hosts: Adobe documentation hosts are used; Frame.io V4 includes the first-party Frame.io developer host `developer.frame.io`, which is a legitimate official source and must not be incorrectly rejected by a strict `*.adobe.com` check.
- Repeated Commerce method/path pairs represent distinct deployment variants or GraphQL service hosts (PaaS, SaaS, on-premises, Catalog Service). The repeated Firefly `GET /v2/status/{jobId}` path is not a duplicate: Remove Background uses `https://image.adobe.io`; Photoshop API v2 uses `https://photoshop-api.adobe.io`. The Remove Background record now explicitly records its correct host.
- Additional official reference surfaces: **10 total**; **9** require endpoint-level mapping or subfamily review, and **1** (Lightroom API) reached end of life on **2026-07-31** and must not be newly integrated. Adobe Stock is already in the selected ten families and is not an additional pending item.
- PDF Services sub-API review now lists PDF Embed, Document Generation, PDF Extract, PDF Accessibility Auto-Tag and PDF Electronic Seal with official Adobe source links. The existing 9-entry PDF Services catalog is not full coverage of those services.
- Adobe Developer Console's API catalogue is dynamic and license/permission-gated; the public discovery ledger is not an exhaustive list of every API/service available to every organization.
- Account entitlements: **0/10 verified**; product profiles: **0/10 verified** (OAuth/Identity is not applicable until a deployment is selected); live connections: **0/10 verified**; live API requests performed in this audit: **0**.
- Implementation truth: shared transport and OAuth Server-to-Server token provider exist; Adobe Stock has a dedicated request client; PDF Services has dedicated auth/client code. Most other family clients remain thin adapters/contract scaffolds, and family managers are metadata/contract readers. This is **not** production-complete operation coverage.
- Adobe Master CI run `50751364753` targets the earlier commit `1313d82935d79bc905a90137bb96aee080f45afa`; at last check it remained `pending` with no jobs assigned. No Adobe Master CI run was associated with the audited `main` snapshot `2b29574269bbba61a92a9bbc8320f7d9d4c52692`. Therefore the latest source changes are not CI-verified.
- Prior passing Adobe CI run `50723278151` tested commit `3e405266b39cfabffaa800ba486acf6717a16cee`. It remains historical offline-test evidence only; it does not verify the current main HEAD, account entitlement or live Adobe access.

### Current sign-off

**Repository metadata and contract baseline:** 10 families / 176 partial endpoint records, structurally count-consistent.  
**Official API discovery:** incomplete; 9 additional surfaces/subfamilies still require mapping.  
**Production readiness:** not verified; credentials, account entitlements, product profiles and live calls are absent.  
**CI sign-off:** pending a successful Adobe Master CI run on the latest main commit; the available run is queued without jobs and targets an earlier SHA.


## Final main-branch correction record

- Updated Firefly Remove Background status polling to explicitly use `https://image.adobe.io`; retained the distinct Photoshop API v2 status route on `https://photoshop-api.adobe.io`.
- Expanded the Adobe Acrobat Services sub-API inventory with official references for PDF Embed, Document Generation, PDF Extract, PDF Accessibility Auto-Tag and PDF Electronic Seal.
- Replaced the stale Lightroom candidate instruction with Adobe's current end-of-life state (2026-07-31); no new Lightroom integration should be built.
- Final audit snapshot used main SHA `2b29574269bbba61a92a9bbc8320f7d9d4c52692` before this status-file commit. The current status-file commit is the newest documentation commit.


## Dedicated Adobe API CI activation — 2026-12-21

- The API-only workflow had been stored only under a nested `.github/workflows/global_ecosystem/...` path; GitHub Actions did not list that nested file as an active workflow.
- Added the directly discoverable root workflow: `.github/workflows/adobe-api-ecosystem.yml`.
- GitHub Actions API confirms workflow ID `462176545`, name `ADOBE API ECOSYSTEM CI`, state `active`.
- The workflow runs the API-only Python and PHP suites and watches the Adobe API package, API tests, API CI runners and workflow definition.
- No run is currently associated with the workflow-activation commit `f7b46fca367d29da8bd33705dcd2d926f8bd1721`; workflow activation is verified, but execution/pass is not yet verified.


## Final API-only test coverage corrections — 2026-12-21

- Activated root-level `.github/workflows/adobe-api-ecosystem.yml`; GitHub Actions confirms the workflow is active (workflow ID `462176545`).
- Corrected the dedicated PHP API CI runner so it lints every PHP file under the Adobe API package, executes all family-level `test_*.php` files, and then runs the central Adobe API PHP contract suite. Previously the API-only PHP runner executed only the central test and omitted the family-level PHP test files.
- Added matching Python and PHP regression assertions for the 10-family / 176-entry inventory, 9 pending + 1 end-of-life additional reference split, Stock not appearing in pending discovery, Lightroom end-of-life status, and the two distinct Firefly/Photoshop status hosts.
- The dedicated API workflow has had queued/cancelled attempts while commits were arriving in quick succession. Final pass/fail remains **PENDING** until a run on the final code commit completes; do not infer success from workflow activation or older master CI results.
