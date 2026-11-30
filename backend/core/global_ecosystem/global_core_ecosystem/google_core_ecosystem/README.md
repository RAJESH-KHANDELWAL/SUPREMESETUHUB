# GOOGLE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`

## Provider-to-Core hierarchy

The existing package represents this hierarchy without adding another Google folder:

```text
Google
└── What Google does
    ├── Company and provider operations
    │   ├── Product and service development
    │   ├── Cloud, compute, storage and networking
    │   ├── Search, discovery and information services
    │   ├── Workspace, communication and productivity
    │   ├── AI, machine learning and developer platforms
    │   ├── Advertising, commerce and monetization
    │   ├── Maps, geospatial and location services
    │   ├── Android, devices and smart-home products
    │   ├── Media, video and publishing
    │   ├── Business, education and local services
    │   ├── Identity, security, privacy and compliance
    │   └── Payments, subscriptions, accessibility and other services
    └── Google Core Ecosystem
        ├── Provider catalog and manager
        ├── 19 existing Core responsibility/domain packages
        └── Existing product-specific Core packages
```

The 19 responsibility domains are the classification layer for the existing Google product inventory. They are not additional Google companies and do not duplicate product implementations. Product-specific directories remain at their current paths; domain managers discover and classify them through the canonical inventory.

## Mission

Google Core is the provider-level control plane and canonical capability inventory for Google products and services. It coordinates provider identity, product registration, domain classification, capability metadata, tenant context, policy boundaries, discovery, dependency mapping and readiness.

## Existing package structure

- `manager.py`: canonical Python entry point for status, product/domain discovery, offering inventory and dependency metadata.
- `manager.php`: PHP interoperability facade over the shared result contract.
- `catalog.py`: Google provider identity, product-family registry and Core-to-API references.
- `product_catalog.py`: registered Google runtime offerings and their routing metadata.
- `product_ecosystem_index.json`: product inventory index with existing Core paths and API availability metadata.
- `domain_catalog.py`: 19-domain taxonomy and coverage summary.
- `domain_runtime.py`: shared read-only implementation used by the domain managers.
- `contracts.py`: tenant context, secret references, readiness and result contracts.
- `policy.py`: Core metadata and capability guardrails.
- `module_service.py`: reusable read-only service for individual product Core packages.
- `orchestrator.py`: product/domain discovery, health and dependency metadata.
- `service.py`: public ecosystem status and global registry integration.
- `google_*_core_ecosystem/`: existing product-specific and domain-level Core packages.

**Physical-layout rule:** Keep the current root and existing directories. Do not create a second `google/`, `google_services/` or parallel product tree. Do not move product packages merely to make the conceptual hierarchy look nested; the domain catalog and index provide the logical grouping while preserving import paths.

## Coverage domains — what Google does

1. Provider governance and product lifecycle
2. Identity, access and administration
3. Workspace and collaboration
4. Cloud infrastructure and networking
5. Storage, databases and data platforms
6. AI, machine learning and intelligence
7. Analytics and observability
8. Maps, geospatial and travel
9. Developer and application platform
10. Android and mobile
11. Security, privacy and compliance
12. Advertising, commerce and monetization
13. Search, publishing and discovery
14. Media, video and audio
15. Business, education and local services
16. Payments, wallet and subscriptions
17. Consumer devices and smart home
18. Language, accessibility and productivity
19. Specialty and cross-product services

## Layer ownership

| Layer | Owns |
|---|---|
| Google Core | Provider/product identity, domain classification, capability metadata, lifecycle, policy and readiness |
| Google API Ecosystem | Google API catalogs, OAuth flows, SDK clients, API transport and response normalization |
| Google Storage Ecosystem | Durable records, tenant isolation, retention and backups |
| Google Database Ecosystem | Database engines, schemas, queries, migrations and transactions |
| Google Runtime/Engine | Jobs, retries, queues, scheduling and execution |
| Application/UI | User sessions, consent screens, user workflows and product UI |

Core must not duplicate API clients, token exchange, persistence, queue execution or product UI.

## Security and lifecycle rules

1. Tenant and actor identity must come from the authenticated application layer.
2. Registered capabilities do not prove caller authorization, OAuth consent, product entitlement or API availability.
3. Never commit or expose access tokens, refresh tokens, client secrets or private keys.
4. Use least-privilege scopes and explicit consent; use Cloud IAM/workload identity for Cloud workloads where appropriate.
5. Destructive, administrative, publishing, billing and write operations require explicit authorization and audit.
6. Products without a verified API adapter remain catalog-only or eligibility-gated.
7. Report a live connection only after deployment authentication and provider smoke tests succeed.

## Implementation boundary

This package provides catalog, taxonomy, policy metadata and orchestration. Catalog presence does not mean every Google product has a public API or that an account/project is connected. API credentials and live provider verification are not part of this Core package.
