# GOOGLE API ECOSYSTEM

**Parent:** GLOBAL API ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/`

## Provider-to-API hierarchy

The existing package represents this hierarchy without adding another Google folder:

```text
Google
└── What Google exposes for programmatic access
    ├── Workspace APIs
    │   ├── Gmail, Drive, Calendar, Contacts
    │   ├── Docs, Sheets, Slides, Forms
    │   ├── Chat, Meet, Admin SDK and People
    ├── Cloud and developer APIs
    │   ├── Google Cloud, Firebase
    │   └── Vertex AI and Gemini
    ├── Maps and location APIs
    │   └── Google Maps Platform
    ├── Business, advertising and measurement APIs
    │   ├── Business Profile and Google Ads
    │   └── Google Analytics
    └── Search and media APIs
        ├── Search Console
        └── YouTube
        ↓
    Google API Ecosystem
        ├── Provider API registry
        └── Existing product-specific API packages
```

This is a logical grouping of the existing API packages. The current folders remain at their existing paths; no parallel `google/` or `google_api_services/` directory is required.

## Existing provider structure

- `google_api_ecosystem.py` — provider registry, API-family list, child catalog and integration metadata.
- `google_*_api_ecosystem/` — existing product-specific API catalogs and adapter boundaries.
- The registry currently lists 23 API-family packages. A listed family is catalog metadata; it is not proof that every endpoint, scope or account entitlement is available.
- The shared provider adapter is `backend/integrations/providers/google.py`.

## Core/API responsibility boundary

- **Google Core** owns Google's provider/product inventory, what each product does, domain classification, capabilities, lifecycle, policy and readiness.
- **Google API Ecosystem** owns programmatic access: API families, endpoints and versions, OAuth/API-key authentication boundaries, scopes, SDK/client adapters, request/response handling, quotas and API-specific errors.
- A Google product may exist in Core even if it has no public API or supported API adapter. Core catalog presence must never be treated as API availability.

## Integration setup

Configure server-side environment variables in the deployment secret manager:

- `GOOGLE_CLIENT_ID`
- `GOOGLE_CLIENT_SECRET`
- `GOOGLE_REDIRECT_URI`

Gemini Developer API is separate from Google Workspace OAuth. Configure `GOOGLE_GEMINI_API_KEY` or use a user-supplied key only through a secure, server-side secret flow. Never commit credentials.

## Security and ownership

- Use least-privilege OAuth scopes and validate redirect URIs.
- Store refresh tokens in encrypted, tenant-scoped secret storage.
- Never log, return, or expose access tokens, refresh tokens, or API keys.
- Implement disconnect, revocation, rotation, quota and request-timeout handling before enabling multi-user connections.
- Keep Google-owned APIs under this provider; use cross-ecosystem references rather than duplicating catalogs.

## Status semantics

`NEEDS_CONFIGURATION` means required environment settings are absent.  
`CONFIGURED_NOT_VERIFIED` means settings are present, not that a provider call succeeded.  
Only successful deployment-level authorization and API smoke tests may mark an integration connected.


## Current API family inventory (0 registered families)



## Canonical folder rule and API manager contract

Each product API package is a direct folder named `google_<product_slug>_api_ecosystem/` containing `manager.py` and `manager.php` only for the requested product-manager structure. Do not add nested `google/`, product-name, `api_ecosystem/`, endpoints, methods or features folders. Preserve correct existing files and audit actual paths before creating or changing anything.

API managers should document only verified official APIs: canonical name, docs/source verification date, status/version, official endpoints/methods, auth/OAuth scopes/permissions, data models, request/response, pagination, quotas/rate limits, billing, SDKs, lifecycle, errors, country/region/eligibility restrictions, privacy/security, and live-connection status. Python/PHP contracts must remain equivalent. Never invent an API or endpoint; use `NO_OFFICIAL_API`, `NOT_VERIFIED` or `LIMITED_ACCESS` as appropriate.

**Catalog entry is not a live integration.** The existing family registry is 0 families, not the entirety of Google's APIs. Core's product index currently lists 129 offerings; product-to-API mapping must be verified rather than blindly one-to-one.

## Official sources

- https://developers.google.com/apis-explorer
- https://developers.google.com/
- https://cloud.google.com/products
- https://docs.cloud.google.com/docs/product-list
