# BADA BUSINESS API ECOSYSTEM

This existing API package retains its backward-compatible resource catalog facade and exposes product-level API capability metadata.

## Product-level API manager

```python
from backend.api.global_ecosystem.global_api_ecosystem.bada_business_api_ecosystem import BadaBusinessProductAPIManager
manager = BadaBusinessProductAPIManager()
print(manager.get_api())
print(manager.status())
```

## Community course packages

- `community_49_gmail_basics/` — GMAIL BASICS (Course ID 49), a read-only API catalogue facade aligned with the matching Bada Business CORE course package.

The provider's public API contract has not been established. API status remains `NOT_VERIFIED`; no network/API calls, authentication, scopes or provider endpoints are implemented. The manager reads status from the matching existing CORE package. Canonical provider resources remain in `backend/global_ecosystem/global_bada_business_ecosystem/platform_resources/`.
