# Adobe API Implementation Status

Review date: 2026-12-19.

## Scope of this update
The first readiness gate (identify the official API/product family, current public documentation, authentication/setup guidance, version/deployment distinctions, and account entitlement requirements) has been completed as a public-documentation review for all eight registered families. This is not a claim that the user's Adobe organization has those entitlements.

## Verified repository state
- Canonical API family declarations: 8.
- Python adapter boundaries and machine-readable contracts: 8/8.
- Offline contract tests: 8/8 present and passed in Adobe Ecosystem Master CI run #157 (run ID 50466185409; commit f6d8d6628df9253a3a7a2024c444866a98e8c0da). All three jobs passed: Python regression tests, PHP syntax/contracts, and root-to-backend CI delegation.
- Official public documentation/setup references recorded in family contracts: 8/8.
- Account-specific entitlement/product profile verified: 0/8 (requires access to the user's Adobe organization and Developer Console project).
- Product-specific endpoint catalogs populated and contract-tested: 0/8.
- OAuth/API authentication implemented and verified end-to-end: 0/8.
- Live authenticated API smoke tests executed: 0/8.
- Production API connections verified: 0/8.

## Eight-family public documentation findings
1. PDF Services API — official API and getting-started documentation recorded. Adobe credentials and access token are required.
2. Acrobat Sign — REST API v6 documentation recorded. The account-specific regional API access point must be discovered using the documented baseUris flow.
3. Firefly Services — official API and getting-started documentation recorded. Enterprise role and Firefly product assignment may be required.
4. Creative Cloud assets — the current Cloud Storage and Collaboration API v1 reference is recorded. Creative Cloud Libraries is separately documented as a legacy path; Adobe says it is not accepting new integrations.
5. Experience Platform — official API reference index recorded. It contains multiple APIs with distinct authentication requirements; Privacy Service and Reactor have separate authentication guides.
6. Adobe Commerce — official REST API and authentication documentation recorded. PaaS/on-prem and Cloud Service have materially different endpoint and authentication models; deployment type must be confirmed.
7. Frame.io — Frame.io V4 documentation recorded. A provisioned V4 account administered through Adobe Admin Console is required; legacy API is separate.
8. Adobe OAuth / Identity — official authentication and IMS token reference recorded. Server-to-server uses OAuth client_credentials; scopes and enabled APIs are project-specific.

## Account-specific evidence still required
For each family, confirm from the user's Adobe Developer Console/Admin Console:
- Whether the API is available to the user's organization/subscription and can be added to the project.
- The actual product profile(s), organization/tenant identifiers, scopes and quotas shown for that project.
- The exact API version, deployment/region and base URL shown in the current official API reference or account configuration.
- Whether the API credential can generate a token and call an approved read-only/test endpoint.

Do not request or store client secrets in source files or chat. Use a secure secret store and least-privilege credentials.

## Required next implementation gates
1. Complete the account-specific entitlement and project-profile verification for all eight families.
2. Populate endpoint catalogs only from the selected official API references, including methods, paths, versions, schemas, scopes and quotas.
3. Implement each family's supported authentication flow and secure token lifecycle.
4. Add tenant authorization, audit logging, secret redaction, quota handling and webhook signature verification where documented.
5. Run mocked contract tests, then sandbox/live integration smoke tests with approved credentials.
6. Update status only from observed test evidence.

Adapter scaffolds and public documentation references do not prove account entitlement, production readiness or live connectivity.
