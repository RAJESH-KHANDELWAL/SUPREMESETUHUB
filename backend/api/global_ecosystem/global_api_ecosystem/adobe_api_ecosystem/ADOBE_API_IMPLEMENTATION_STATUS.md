# Adobe API Implementation Status

Review date: 2026-12-18.

## Verified repository structure

- Canonical API families: 8/8.
- Shared transport package: present.
- Python family adapter boundaries: 8/8.
- Machine-readable family contracts: 8/8.
- Offline family contract tests: 8/8; moved to singular `test/` directories.
- Product-only placeholder directories removed: 97 (their generic, byte-identical manager pairs did not implement product APIs).
- Python/PHP catalog references: both expose the same 26-name Adobe Experience Platform reference snapshot.
- Root CI entry points delegate to the backend CI runners.
- Six Adobe API workflow mirrors use the same workflow content.

## Implementation and verification status

- Product-specific endpoint catalogs populated: 0/8.
- OAuth grant/token refresh implementation verified: 0.
- Adobe product entitlements verified: 0.
- Live authenticated API smoke tests executed: 0.
- Shared live Adobe provider adapter found at the previously referenced integration path: no.
- The 26-name reference snapshot is sourced from https://developer.adobe.com/experience-platform-apis/ and dated 2026-11-30. It is an Experience Platform reference list, not an implementation count or a complete Adobe API inventory.

## CI coverage

The Adobe API Python CI runner is configured to execute the eight family contract tests and the global catalog/shared-transport tests. The PHP CI runner validates the PHP catalog and canonical family structure. The pull-request workflow run is the required evidence for this revision; do not infer a passing result before GitHub Actions reports it.

## Required before production

1. Confirm the exact Adobe product API and API version enabled for the target organization.
2. Record official base URL, endpoint paths, request/response schemas, scopes and product profile requirements.
3. Implement the correct OAuth grant and secure token refresh/revocation lifecycle for that API.
4. Add tenant authorization, audit logging, secret redaction, quota handling and product-specific webhook verification.
5. Run mocked contract tests, then sandbox/live integration smoke tests with approved credentials.
6. Update status only from observed test evidence.

No production readiness or live connectivity is claimed by the presence of adapter scaffolds.
