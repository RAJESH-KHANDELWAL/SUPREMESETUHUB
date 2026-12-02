# GLOBAL DOMAIN CORE ECOSYSTEM Architecture

```
GLOBAL DOMAIN CORE ECOSYSTEM
├── Canonical JSON provider directory
│   └── provider_directory_registry.json (70 providers / 18 categories)
├── Provider CORE packages (70)
│   ├── authentication
│   ├── capabilities
│   ├── docs
│   ├── events
│   ├── lifecycle
│   ├── models
│   ├── schemas
│   ├── security
│   ├── services
│   └── tests
├── Category/support packages (8; not provider records)
├── Catalog, contracts, policy and read-only runtime
└── GLOBAL DOMAIN API ECOSYSTEM (separate layer and separate JSON registry)
```

## Inventory rules

- `provider_directory_registry.json` is the canonical machine-readable provider inventory.
- `DOMAIN_PROVIDER_INVENTORY.md` is its human-readable companion.
- Provider counts are taken from the JSON `providers` array, not from the total number of directories. Category/support directories must not be counted as providers.
- The CORE package list and the API provider list are maintained independently, with matching provider identities where an API contract package exists.

## Layer boundaries

CORE describes provider identity, capabilities, lifecycle, models, schemas, security metadata and documentation references. API describes provider API contracts, authentication metadata, clients, endpoints, adapters, schemas, rate-limit metadata and webhook contracts.

Provider registration does not imply a verified public API, live integration, configured credentials, or permission to perform external operations. Live transport and domain/DNS operations remain disabled.
