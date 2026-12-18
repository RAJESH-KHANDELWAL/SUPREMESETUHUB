# Adobe API Ecosystem

Canonical Adobe API provider catalog for SUPREMESETUHUB.

## Canonical API families

| Family | Responsibility |
|---|---|
| PDF Services | Document conversion and PDF operations |
| Acrobat Sign | Agreements, participants and signing workflows |
| Firefly Services | Supported generative services |
| Creative Cloud and Assets | Documented asset and Creative Cloud APIs |
| Experience Platform | Product- and organization-scoped Experience Platform APIs |
| Commerce | Adobe Commerce APIs for deployed/authorized instances |
| Video and Frame.io | Media collaboration and Frame.io APIs |
| OAuth and Identity | OAuth configuration boundary and Developer Console metadata |

Only these eight documented API-family boundaries belong directly under this API ecosystem. Adobe applications and products are not automatically APIs. Product-only placeholder directories with generic, identical managers have been removed rather than implying unsupported API availability.

The official Experience Platform reference snapshot currently lists 26 API names. That is a reference inventory, not 26 implemented endpoints and not a complete inventory of every Adobe API. See `official_api_reference_catalog.py` and its official source link.

Each family has a Python adapter boundary, machine-readable API contract and offline contract test. A blank endpoint catalog is intentional until exact endpoints, API versions, OAuth scopes and entitlements are verified against applicable official Adobe documentation.

## Shared transport

`shared/` contains HTTPS transport, a token-provider protocol, normalized errors, conservative idempotent retries and a pagination helper. It does not guess API hosts or implement a universal OAuth grant. Family clients must receive an official HTTPS base URL and a secure token provider.

## Security and setup

- Configure the required API product and OAuth scopes in Adobe Developer Console: https://developer.adobe.com/console/
- Store credentials and refresh/access tokens only in a managed secret store.
- Use least-privilege scopes and tenant/organization isolation.
- Never commit credentials, log tokens, or expose secrets to browser code.
- Validate ownership and authorization before each operation.
- Add product-specific webhook signature verification only from official specifications.
- Do not retry non-idempotent POST requests automatically.

## Status semantics

`ADAPTER_SCAFFOLD` means structure and offline contracts exist. It does not mean an API endpoint is implemented, the account has entitlement, OAuth works, or a live connection is verified. Mark connected only after a successful authenticated product-specific smoke test.

No shared live Adobe provider adapter was found at the previously referenced integration path during this repository review; this API layer does not claim one exists.
