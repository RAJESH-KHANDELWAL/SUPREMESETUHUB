# Adobe Official API Discovery — Phase 1

Review date: 2026-12-20  
Repository branch: `main`  
Scope: public Adobe-owned developer documentation; not account-entitlement verification.

## Result

The existing nine-family / 162-record repository inventory is a selected, partial implementation scope. It is not the complete Adobe API catalogue.

Adobe explicitly states that the APIs tab in Developer Console lists all currently available Adobe APIs, that the list is updated regularly, and that some services are license- or permission-gated. The directory is therefore dynamic and organization-dependent; public documentation alone cannot establish which APIs are available to this repository's owner.

## Official discovery sources reviewed

| Source | Official URL | Discovery result |
|---|---|---|
| Adobe API directory | https://developer.adobe.com/apis | Human-facing directory of product APIs and documentation; dynamic listing |
| Developer Console APIs and services | https://developer.adobe.com/developer-console/docs/guides/apis-and-services | Separates APIs from Events, Plugins, Runtime and SDK Downloads; availability depends on license and permissions |
| Creative Cloud Developer Platform | https://developer.adobe.com/creative-cloud/ | Lists app extensibility through APIs, SDKs and Events; each app surface requires classification |
| Adobe Stock API documentation | https://developer.adobe.com/stock/docs/ | Official Adobe Stock API reference; API key / allow-list workflow documented |
| Adobe Experience Platform APIs | https://developer.adobe.com/experience-platform-apis/ | Collection of product API references; one product family, not a global Adobe catalogue |
| Adobe Analytics API 2.0 | https://developer.adobe.com/analytics-apis/docs/2.0/ | Official Analytics 2.0 REST API reference |
| Adobe Marketo APIs | https://developer.adobe.com/marketo-apis/ | Official product API reference; sub-API and authentication boundaries need enumeration |
| Adobe Journey Optimizer APIs | https://developer.adobe.com/journey-optimizer-apis/ | Official product API reference |
| Adobe Journey Optimizer B2B APIs | https://developer.adobe.com/journey-optimizer-b2b-apis/ | Official product API reference; classify inbound service contracts separately |
| Adobe Experience Manager APIs | https://developer.adobe.com/experience-cloud/experience-manager-apis/ | Official API reference collection; versions and experimental status need review |
| Customer Journey Analytics APIs | https://developer.adobe.com/cja-apis/docs/ | Official product API reference |
| Adobe Workfront APIs | https://developer.adobe.com/workfront-apis/ | Official product API reference |
| Adobe Workfront Fusion APIs | https://developer.adobe.com/workfront-fusion-apis/ | Official API reference; experimental/lifecycle status must be preserved |
| Acrobat Sign Analyzer API | https://developer.adobe.com/acrobat-sign/docs/overview/developer_guide/analyzer | Official API reference within Acrobat Sign documentation |
| Photoshop API | https://developer.adobe.com/firefly-services/docs/photoshop/ | Official Photoshop API reference; family boundary versus Firefly Services needs reconciliation |
| Lightroom API | https://developer.adobe.com/lightroom/lightroom-api-docs/ | Official API reference; partner entitlement and consent requirements need review |

## Classification decisions

1. Adobe Stock is a confirmed additional official API reference candidate and must be included in the next family-boundary review. Do not count it as a fully implemented family yet.
2. Photoshop, Lightroom, Marketo, Journey Optimizer, Journey Optimizer B2B, Experience Manager, Customer Journey Analytics, Workfront, Workfront Fusion and Acrobat Analyzer have official reference surfaces requiring endpoint enumeration and family/subfamily decisions.
3. Creative Cloud app extensibility is not one blanket REST API family. Separate documented REST APIs from UXP/SDK/CEP plugins, scripts, events and desktop-host interfaces.
4. Keep Events, Plugins, SDKs, App Builder and Runtime out of the API-family count unless an Adobe source explicitly documents an API interface.
5. Do not inflate the family count by counting overlapping product pages or sub-APIs twice.

## Verification boundary

- Public official reference found: yes, for the sources listed above.
- Complete scrape/export of the dynamic Adobe Developer API directory: not completed.
- Current user's Developer Console API list: not inspected; requires authorized account access.
- Organization license/product-profile entitlements: not verified.
- Live authentication or endpoint calls: not performed.
- Existing 9 families / 162 endpoint entries: remain partial and unchanged by this discovery report.

## Next actions

1. Capture every API entry visible in the signed-in Developer Console (or an authorized export/screenshot), preserving product name and availability state.
2. Reconcile each directory entry to its first-party documentation URL.
3. Classify each entry as top-level API family, sub-API, SDK/plugin, event, runtime service or non-API.
4. Enumerate operations, HTTP methods, versions, base URLs, regions, auth grant, scopes, product profiles, quotas, pagination and deprecation status from each official reference.
5. Update the canonical JSON inventory and generate matching Python/PHP catalogues with parity tests.
6. Only then finalize the total family and endpoint counts.

## Primary evidence

- Adobe Developer Console says the APIs tab lists currently available APIs and is updated regularly; services may require licenses or permissions: https://developer.adobe.com/developer-console/docs/guides/apis-and-services
- Adobe's Creative Cloud platform describes app extensibility using a mixture of APIs, SDKs and Events: https://developer.adobe.com/creative-cloud/
- Adobe Stock's official documentation describes its API and Developer Console key/allow-list workflow: https://developer.adobe.com/stock/docs/Affiliate-API-workflow.pdf


## Public directory inspection — 2026-12-20 follow-up

The public directory URL was opened and checked again:
- https://developer.adobe.com/apis — page title and directory shell are accessible; the returned public page exposes the heading, product/API browsing controls and filters, but does not expose the full entry dataset in the retrieved page content.
- This inspection therefore does **not** establish a complete entry count or a complete entry-by-entry audit.
- Adobe's official Developer Console guide confirms that the signed-in APIs tab lists currently available APIs, is updated regularly, and that API visibility/addability can depend on license and permissions: https://developer.adobe.com/developer-console/docs/guides/apis-and-services
- Adobe distinguishes REST APIs from Events, Plugins, Runtime and SDK Downloads. These must be classified separately rather than counted as API entries: https://developer.adobe.com/developer-console/docs/guides/apis-and-services
- Adobe's Creative Cloud platform also mixes APIs, SDKs, Events, plugins and scripts across products; each capability must be classified from its own official documentation: https://developer.adobe.com/creative-cloud

### Correct status after this inspection

| Audit item | Status |
|---|---|
| Public Adobe API directory URL opened | DONE |
| Public directory page structure / filters inspected | DONE |
| Full public directory entries extracted and enumerated | PENDING |
| Every directory entry reconciled to official API documentation | PENDING |
| Signed-in Developer Console API list inspected | BLOCKED — account view not supplied |
| Final exhaustive API family and endpoint counts | PENDING |

**Audit conclusion:** Keep “full Adobe API directory entry-by-entry check” as **PENDING**. Overall discovery is **IN PROGRESS**, not complete. The next required evidence is an export or screenshots of the Developer Console APIs tab and, where available, the public directory's fully expanded product/API entries. Do not share passwords, client secrets, private keys or access tokens.
