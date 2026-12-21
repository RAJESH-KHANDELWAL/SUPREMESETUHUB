# Adobe Official API Discovery — consolidated audit

Review date: 2026-12-21  
Repository branch: `main`  
Scope: `backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/` only.  
Evidence policy: Adobe-owned official developer documentation only. This review does not access the user's Adobe account or private Developer Console project.

## Current selected implementation scope

The repository currently records **10 selected API families and 176 method/path records**. All ten family catalogs are explicitly partial; this is not the complete Adobe API catalogue.

| Selected family | Recorded entries | Current boundary |
|---|---:|---|
| Acrobat Sign | 26 | Partial; Analyzer is a separately documented subfamily candidate |
| Adobe Analytics API 2.0 | 7 | Partial; distinct from Customer Journey Analytics |
| Adobe Commerce | 13 | Partial; PaaS/on-premises and SaaS routes/authentication differ |
| Creative Cloud Assets / Cloud Storage | 49 | Partial; do not conflate current Cloud Storage APIs with legacy Libraries APIs |
| Experience Platform | 10 | Partial; includes deprecated Data Access routes clearly marked deprecated |
| Firefly Services | 7 | Partial; Photoshop API v2 belongs under this current service boundary |
| Adobe OAuth / Identity | 1 | Authentication reference only; does not grant product entitlements |
| PDF Services | 9 | Partial; Acrobat Services sub-API coverage needs expansion |
| Frame.io V4 | 40 | Partial; Frame.io's official developer documentation host is used for one source |
| Adobe Stock | 14 | Partial; dedicated Python/PHP request clients and offline tests exist |
| **Total** | **176** | **Partial reference catalog** |

## Contract integrity checks

- All ten contract arrays match their declared `catalog_audit.endpoint_count`; total is 176.
- Each endpoint record has a method and path.
- Endpoint evidence uses Adobe-owned documentation hosts, including `developer.adobe.com`, `experienceleague.adobe.com` and `developer.frame.io`. The Experience Platform and Frame.io source hosts must not be incorrectly rejected by a validator that allows only `developer.adobe.com`.
- Repeated method/path pairs in Adobe Commerce represent different deployment hosts or GraphQL services (PaaS, SaaS, on-premises, Catalog Service); they are not automatically duplicate records.
- The repeated Photoshop status route in Firefly documentation belongs to different documented Photoshop operations/context. It must be reconciled by service/operation identity, not deleted solely because method and path match.
- Adobe Experience Platform's three Data Access records are explicitly marked deprecated in the contract. Keep lifecycle status visible and do not present them as current recommended integrations.
- No endpoint catalog is exhaustive. The `verified_against_official_docs` flag is repository metadata, not proof of a fresh independent verification of every operation.

## Ten additional official API reference surfaces — classified

These ten references are **not ten new top-level API families**. Seven are additional product API groups; two are subfamily candidates under existing product families; one legacy API is end-of-life.

| Official reference | Classification / current disposition |
|---|---|
| Marketo Engage APIs | Additional product group; split REST, SOAP, JavaScript, User Management and Data Ingestion before cataloguing |
| Journey Optimizer APIs | Additional product group; endpoint enumeration pending |
| Journey Optimizer B2B APIs | Content Assets are Adobe-hosted APIs; External Actions is an inbound integration contract implemented by an external service |
| Experience Manager as a Cloud Service APIs | Additional product group; enumerate OpenAPI groups and preserve experimental labels |
| Customer Journey Analytics APIs | Additional product group; distinct from traditional Analytics API 2.0 |
| Workfront Platform APIs | Additional product group; split Workflow, Planning, Intake, Document Webhooks and Review/Approvals |
| Workfront Fusion APIs | Additional product group; current public API release is experimental and incremental |
| Acrobat Analyzer REST API | Subfamily candidate under Acrobat Sign; regional base URI must be resolved before calls |
| Photoshop API | Subfamily of Firefly Services; Photoshop API v2 is generally available |
| Lightroom API | Legacy API reached end of life on **2026-07-31**; do not create a new integration; follow Adobe migration guidance to Photoshop API v2 |

Nine surfaces still need endpoint-level mapping or subfamily integration review. Lightroom is lifecycle-closed and is not an integration backlog item.

## Acrobat Services sub-API coverage

Adobe documents five main Acrobat Services APIs: PDF Services, PDF Embed, Document Generation, PDF Extract and PDF Accessibility Auto-Tag. Adobe also documents a separate PDF Electronic Seal API. The current nine-entry PDF Services contract must not be mistaken for complete coverage of all these APIs.

Required follow-up:
1. Map PDF Embed API separately (including its distinct access model).
2. Enumerate Document Generation operations and supported SDK/REST boundaries.
3. Expand PDF Extract coverage, including JSON and PDF-to-Markdown capabilities where documented.
4. Map PDF Accessibility Auto-Tag operations and preserve documented file/page/rate limits.
5. Audit PDF Electronic Seal as its own API surface and record CSC/TSP and credential requirements.
6. Keep the shared PDF Services operations separate from the above API products when Adobe documentation does so.

## Other confirmed product/API boundaries

- **Acrobat Analyzer:** official documentation describes regional routing. Resolve the tenant API base URI through `GET /baseUris` on the NA1 resolver, then use the returned `apiAccessPoint`. Documented operations include document upload, document search, document detail and attributes. It requires a Technical Account and OAuth server-to-server access.
- **Photoshop:** Photoshop API v2 is generally available and is the current unified Photoshop/Lightroom-style Firefly Services surface. Do not add a duplicate Photoshop top-level family.
- **Lightroom:** Adobe's deprecation notice states end of life on 2026-07-31. Do not create a new legacy Lightroom adapter.
- **Commerce:** PaaS/on-premises and SaaS differ in endpoint availability, URL structure and authentication. Keep deployment variants explicit.
- **Workfront Fusion:** public API v3 is experimental and being released incrementally. Preserve this lifecycle status.
- **Journey Optimizer B2B:** Content Assets and External Actions have different directions and contracts; do not treat both as Adobe-hosted REST endpoints.
- **Creative Cloud application SDKs/plugins:** Illustrator, InDesign, Premiere Pro, After Effects and Bridge SDK/plugin surfaces must not inflate the REST API count unless an official API reference documents a REST/API interface.

## Access, authentication and production readiness

- Account entitlements verified: **0/10**.
- Product profiles verified: **0/10**.
- Live API connections verified: **0/10**.
- Live API requests performed in this audit: **0**.
- Credentials, organization licenses, product profiles, scopes, quotas and regional configuration must be verified separately for each API.
- OAuth or an API key alone does not prove product entitlement.
- Most non-Stock family clients remain thin metadata/transport scaffolds; the presence of a family folder, manager or contract does not mean all operations are implemented. Stock has dedicated request clients; PDF Services has additional authentication/client code. Production readiness requires per-family operation implementations and authorized integration tests.

## CI evidence

- Latest `main` at this review: `de771f92b2bdf5ed7e29a71ce82d926b0328e803`.
- Adobe Master CI run `50750037925` for this exact commit was still pending and had no job assigned when checked. Do not label the latest commit CI-PASS until this run completes.
- The previously successful Adobe Master CI run `50723278151` tested commit `3e405266b39cfabffaa800ba486acf6717a16cee`. The compare from that commit to this review found only the Adobe API inventory/status documentation changed inside this Adobe API directory; implementation code and tests were unchanged. Its prior offline test results remain useful code evidence, but they do not replace a fresh run on the latest commit.
- Offline tests do not verify credentials, organization entitlement, live token issuance or live production connectivity.

## Official Adobe sources reviewed

- Adobe API directory: https://developer.adobe.com/apis
- Developer Console API/service availability and license gates: https://developer.adobe.com/developer-console/docs/guides/apis-and-services
- Marketo Engage: https://developer.adobe.com/marketo-apis/
- Journey Optimizer: https://developer.adobe.com/journey-optimizer-apis/
- Journey Optimizer B2B: https://developer.adobe.com/journey-optimizer-b2b-apis/
- Experience Manager APIs: https://developer.adobe.com/experience-cloud/experience-manager-apis/
- Customer Journey Analytics: https://developer.adobe.com/cja-apis/docs/
- Workfront Platform: https://developer.adobe.com/workfront-apis/
- Workfront Fusion: https://developer.adobe.com/workfront-fusion-apis/
- Acrobat Analyzer: https://developer.adobe.com/acrobat-sign/docs/overview/developer_guide/analyzer
- Photoshop API v2: https://developer.adobe.com/firefly-services/docs/photoshop/
- Lightroom end-of-life notice: https://developer.adobe.com/firefly-services/docs/lightroom/getting-started/deprecation-announcement/
- Acrobat Services overview: https://developer.adobe.com/document-services/docs/overview/
- PDF Embed API: https://developer.adobe.com/document-services/apis/pdf-embed/
- Document Generation: https://developer.adobe.com/document-services/docs/overview/document-generation-api/
- PDF Extract: https://developer.adobe.com/document-services/docs/overview/pdf-extract-api/
- PDF Accessibility Auto-Tag: https://developer.adobe.com/document-services/docs/overview/pdf-accessibility-auto-tag-api/
- PDF Electronic Seal: https://developer.adobe.com/document-services/docs/overview/pdf-electronic-seal-api/
- Adobe Stock API: https://developer.adobe.com/stock/docs/api/
- Adobe Commerce REST: https://developer.adobe.com/commerce/webapi/rest/
- Adobe Commerce GraphQL: https://developer.adobe.com/commerce/webapi/graphql/

## Audit conclusion

The ten-family/176-entry repository inventory is internally count-consistent and source-attributed, but remains a partial catalog. The old phase-one notes that described nine families/162 entries and treated Stock as pending are superseded by this consolidated review. Do not claim complete Adobe API discovery, complete endpoint coverage, production-ready adapters, account entitlement, or live connectivity until the corresponding evidence exists.
