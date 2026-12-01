# BADA BUSINESS CORE ECOSYSTEM

This existing package owns Bada Business domain rules, read-only resource discovery, policies and orchestration.

## Product-level CORE manager

The product manager is integrated into this existing package; no duplicate nested ecosystem folder is created.

```python
from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem import BadaBusinessProductCoreManager
manager = BadaBusinessProductCoreManager()
print(manager.get_product())
print(manager.status())
print(manager.capabilities())
```

## Community course packages

- `community_49_gmail_basics/` — GMAIL BASICS (Course ID 49), with Python/PHP read-only managers using the canonical provider link registry.

Provider facts remain in the canonical `backend/global_ecosystem/global_bada_business_ecosystem/` resource catalog. CORE does not duplicate provider URLs, prices, courses, program descriptions or event snapshots.

Existing CORE modules, policies, adapters, tests and PHP interoperability remain in place. Registration submission, payment processing, order creation and live provider connectivity are disabled. No official public Bada Business API or live provider connection is verified.
