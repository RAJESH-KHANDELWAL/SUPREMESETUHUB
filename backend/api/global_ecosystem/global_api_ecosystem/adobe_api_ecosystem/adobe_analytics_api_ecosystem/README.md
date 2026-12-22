# Adobe Analytics API 2.0

Official Adobe REST API family for Adobe Analytics reporting and administration capabilities.

## Scope

This folder records the current Analytics 2.0 API surface only. It does not combine Analytics data-collection APIs or Customer Journey Analytics APIs into this family.

## Authentication and routing

- Supported methods documented by Adobe: OAuth User and OAuth Server-to-Server, selected according to the Developer Console project.
- Send `x-api-key` and `Authorization: Bearer <ACCESS_TOKEN>` headers.
- Use Discovery to obtain the Global Company ID. Company-scoped routes use `https://analytics.adobe.io/api/{GLOBAL_COMPANY_ID}`.
- Product-profile permissions govern access. At minimum, reporting integrations need Report Suites, Metrics and Dimensions permissions.

## Current verified endpoint snapshot

The machine-readable `api_contract.json` records seven routes verified against Adobe's official API 2.0 documentation: Discovery, Dimensions (list and item), Metrics (list), Reporting (create report), and Projects (list and item).

This is a **partial reference catalog**, not a complete enumeration of Analytics API operations. The official endpoint index lists additional endpoint groups which must be added from their individual guides.

## Lifecycle

New integrations target Analytics API 2.0. Adobe retired Analytics API 1.4 reporting and administration APIs on 2026-08-31. Data collection APIs are separate and are not covered by that retirement statement. Do not add legacy 1.4 routes or WSSE authentication.

## Implementation status

This folder provides a contract-backed adapter and metadata managers. It is not a live connector: account entitlement, product-profile assignment, credentials, token issuance and live requests remain unverified. No API call is made by the metadata manager.

## Official sources

- API overview: https://developer.adobe.com/analytics-apis/docs/2.0/
- Endpoint guides: https://developer.adobe.com/analytics-apis/docs/2.0/guides/endpoints/
- Getting started and permissions: https://developer.adobe.com/analytics-apis/docs/2.0/guides/
- OAuth: https://developer.adobe.com/analytics-apis/docs/2.0/guides/oauth
- Migration and retirement: https://developer.adobe.com/analytics-apis/docs/2.0/guides/migration
