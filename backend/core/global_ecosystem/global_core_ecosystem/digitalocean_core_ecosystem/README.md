# DIGITALOCEAN CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/digitalocean_core_ecosystem/`

## Official product directory

The canonical product inventory is maintained in `product_catalog.py` and exposed through `manager.py`. It is transcribed from the official DigitalOcean Product Home, which groups its documentation into AI-Native Cloud, Compute, Data Services, Storage, Managed Databases, Containers and Images, Networking, and Management.

- Official source: https://docs.digitalocean.com/products/
- Inventory snapshot: 2026-12-01
- Product entries: 49 documentation-index entries, including separately listed database engines, preview entries, and partner/separate-platform entries.
- Classification values distinguish documented products, public/private preview, Marketplace/partner entries, and separate platforms. A docs listing is not proof of account entitlement or regional availability.

## Core structure

- `manager.py`: provider status, capability discovery, product listing and lookup.
- `manager.php`: PHP interoperability facade.
- `catalog.py`: provider identity and five capability registrations.
- `product_catalog.py`: official product directory and classifications.
- `contracts.py`, `policy.py`, `service.py`, `orchestrator.py`: request contracts, guardrails and metadata orchestration.
- `digitalocean_*_core_ecosystem/`: existing capability packages.
- `digitalocean_shared_*_core_ecosystem/`: existing shared responsibility packages.
- `tests/`: structural and contract tests.

## Capability inventory

| Capability | Core package |
|---|---|
| Cloud | `digitalocean_cloud_core_ecosystem` |
| Hosting | `digitalocean_hosting_core_ecosystem` |
| Server | `digitalocean_server_core_ecosystem` |
| Storage | `digitalocean_storage_core_ecosystem` |
| VPS | `digitalocean_vps_core_ecosystem` |

Core remains metadata and request-contract only. It does not resolve credentials, make network requests, retry, persist data or execute provider operations. Registered/documented products do not prove authorization, entitlement, availability or live connectivity.
