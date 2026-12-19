# Adobe API Implementation Status

Review date: 2026-12-19.

## Verified repository state
- Canonical API family declarations: 8.
- Python adapter boundaries and machine-readable contracts: 8/8.
- Offline contract tests: 8/8 present and passed in Adobe Ecosystem Master CI run #156 (run ID 50461704244; commit 43075c74b01f2253aad8fddae2681f91f751175b). The six commits between that tested commit and the current main commit changed only System Intelligence workflow mirrors; no Adobe API files changed.
- Shared transport: HTTPS JSON client, token-provider protocol, normalized errors, idempotent retry policy and pagination helper.
- Product-specific endpoint catalogs populated in the canonical eight-family catalog: 0/8.
- OAuth grant/token refresh implementation verified end-to-end: 0.
- Adobe product entitlements and organization product profiles verified: 0.
- Live authenticated API smoke tests executed: 0.
- Production API connections verified: 0.

## Official authentication guidance reviewed
Adobe authentication is product-specific:
- User-facing integrations may require OAuth Web App, Single Page App or Native App credentials.
- Server-to-server integrations use Adobe OAuth Server-to-Server credentials, subject to product profiles and scopes.
- API-key credentials are suitable only for APIs that explicitly document API-key-only access; an API key does not authenticate a user or prove authorization.
- Adobe Service Account (JWT) credentials reached end of life on 2025-06-30 and must not be used for new server-to-server integrations.

Official references:
- https://developer.adobe.com/developer-console/docs/guides/authentication/
- https://developer.adobe.com/developer-console/docs/guides/authentication/APIKeyAuthentication/
- https://developer.adobe.com/developer-console/docs/guides/services/services-add-api-oauth-s2s/

## Required before production
1. Confirm the exact Adobe API, version, product entitlement and organization product profile for each integration.
2. Record official base URL, endpoint paths, request/response schemas, OAuth scopes and quota requirements.
3. Implement the correct product-specific OAuth/API-key flow and secure token lifecycle.
4. Add tenant authorization, audit logging, secret redaction, quota handling and webhook signature verification where documented.
5. Run mocked contract tests, then sandbox/live integration smoke tests with approved credentials.
6. Update status only from observed test evidence.

Adapter scaffolds do not prove production readiness or live connectivity.
