# GLOBAL AI CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Layer:** CORE  
**Ecosystem ID:** `GLOBAL-AI-CORE-ECOSYSTEM`  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/global_ai_core_ecosystem/`

## Mission

Global AI Core is the canonical provider-level control plane and product inventory for the Bharat-to-global AI ecosystem. It owns provider identity mapping, domain classification, capability metadata, tenant context contracts, Core policy metadata, lifecycle/readiness reporting, discovery and dependency mapping.

The runtime provider registry remains the single source of truth:
`backend/global_ecosystem/global_ai_ecosystem/providers.py`.

Each canonical runtime registry entry maps to exactly one `<provider_id>_core_ecosystem/` package. Compatibility aliases resolve to canonical IDs and do not create duplicate provider identities.

## Google Core-aligned public structure

- `manager.py`: canonical `GlobalAICoreManager`, `get_manager()`, and read-only master-catalog inventory access.
- `manager.php`: PHP interoperability facade with matching read-only master-catalog access.
- `domain_runtime.py`: shared read-only manager for the 43 AI domains.
- `catalog.py`: canonical provider lookup, alias resolution and registry validation.
- `product_catalog.py`: unified provider offering inventory.
- `domain_catalog.py`: 43-domain taxonomy and provider coverage.
- `official_ai_source_registry.json`: dated curated official API/developer documentation baseline.
- `GLOBAL_AI_CORE_OFFICIAL_INVENTORY.md`: scope, classification and evidence rules.
- `PROVIDER_PACKAGE_RECONCILIATION.md`: duplicate identity and adjacent-directory audit.
- `contracts.py`: tenant context, opaque secret reference, readiness and result contracts.
- `policy.py`: capability metadata guardrails and recursive secret-field filtering.
- `request_contracts.py`: strict provider-neutral task payload validation and secret-material rejection.
- `module_service.py`: reusable read-only service for provider Core packages.
- `orchestrator.py`: provider/domain discovery, health, offerings and dependency mapping.
- `ecosystem_service.py`: global registry registration/status and registered-module discovery.
- `service.py`: executor-injected task boundary; execution remains delegated to the application/ENGINE.
- `php/GlobalAICoreContract.php`: PHP 8+ result-contract validation and sanitization.
- `test_global_ai_core_domains.py`: provider, domain, catalog coverage and manager contract tests.
- `<provider_id>_core_ecosystem/`: existing provider-specific Core packages.

Provider packages keep the ten Google Core folders: `authentication/`, `capabilities/`, `docs/`, `events/`, `lifecycle/`, `models/`, `schemas/`, `security/`, `services/` and `tests/`. Do not create duplicate managers or unnecessary nested folders in every provider package.

## Coverage model

The canonical runtime inventory is verified by CI and currently contains at least 68 provider entries. The ecosystem defines 43 AI domains. The product index separately records 17 legacy API aliases and 24 adjacent integration aliases; these compatibility entries are not additional canonical AI providers.

The inventory includes hosted model providers, open model families, agent frameworks, inference infrastructure and enterprise AI platforms. Their original runtime classifications must be preserved. Registration does not imply a public API, entitlement, authenticated account, provider authorization or live integration.

## Complete master Bharat-to-Supreme catalog coverage

The single source of truth remains:
`backend/GLOBAL_SUPREME_ECOSYSTEM_CATALOG.json`.

Global AI Core now exposes the existing catalog through `master_catalog_inventory()` and `get_master_catalog_entry(entry_id)` in Python, with matching `masterCatalogInventory()` and `getMasterCatalogEntry()` PHP methods. The bridge is read-only and loads the source file on demand; it does not copy the catalog into another file, move ownership, create provider records, or generate placeholder entries.

The last verified source snapshot contains:

| Catalog measure | Count |
|---|---:|
| Target unique entries | 2,468 |
| Current unique entries | 246 |
| Remaining unique entries | 2,222 |
| Numbered source rows | 248 |
| Cross-reference rows included in source rows | 2 |
| Master catalog sections | 13 |

The 246 unique entries consist of the catalog's non-cross-reference rows; the two cross-reference rows are also returned by default and retain their canonical entry IDs. The catalog's own count fields are checked whenever the inventory is loaded. If the source file is missing, malformed, or its counts do not reconcile, the bridge raises an explicit error instead of silently returning partial or fabricated data.

The master catalog is cross-ecosystem planning data, not an AI provider count. Global AI Core exposes all current source rows as a read-only planning inventory, while the AI provider registry remains separate and authoritative for provider operations. The 2,468 target is not treated as permission to create folders, files, dummy records or duplicate modules. Only meaningful, individually defined, non-duplicate entries may be added to the master catalog by its owning layer, `GLOBAL_ENGINE_ECOSYSTEM`.

## Core domains

The operational taxonomy contains 43 domains (the original 40-domain baseline plus three adult-specific domains); supplementary official capability taxonomy, standards mappings and 12 master registers are documented in `official_ai_capability_taxonomy.json`. The official-source registry currently contains 31 provider/platform documentation records. These counts measure different things.

The taxonomy contains 43 domains:

1. Bharat Indic and Regional AI
2. Global Foundation Models
3. Open Model Families
4. Natural Language Processing
5. Computer Vision and Document AI
6. Speech, Audio and Voice AI
7. Multimodal and Spatial AI
8. Generative Image and Creative AI
9. Video Intelligence and Generation
10. Music and Sound Generation
11. Developer and Code AI
12. AI Agents and Multi-Agent Systems
13. Search, RAG and Knowledge Retrieval
14. Embeddings, Vectors and Reranking
15. AI Data Engineering and Synthetic Data
16. Model Training and Fine-Tuning
17. Inference, Serving and Model Runtime
18. AI Compute, Accelerators and Infrastructure
19. Edge, On-Device and Robotics AI
20. MLOps, LLMOps and Observability
21. Evaluation, Benchmarking and Testing
22. AI Safety, Security, Governance and Privacy
23. AI Research and Scientific Discovery
24. Healthcare and Life Sciences AI
25. Finance, Risk and Fraud AI
26. Education and Learning AI
27. Agriculture, Food and Natural Resources AI
28. Climate, Environment and Energy AI
29. Industrial, Manufacturing and Quality AI
30. Enterprise and Business AI
31. Legal, Compliance and Public-Sector AI
32. Cybersecurity and Threat Intelligence AI
33. Geospatial and Remote-Sensing AI
34. Commerce, Retail and Marketing AI
35. Transportation and Mobility AI
36. Construction, Architecture and Real Estate AI
37. Media, Entertainment and Gaming AI
38. Human Resources and Workforce AI
39. Digital Twins and Simulation AI
40. Specialized and Emerging AI

Provider-to-domain assignment is metadata classification, not a claim that every provider offers every capability. Entries without a reliable primary classification remain in the specialized and emerging domain until reviewed.

## Layer ownership

| Layer | Owns |
|---|---|
| Global AI Core | Canonical provider identity, registry mapping, domain classification, capability metadata, Core policy, lifecycle, readiness, discovery and read-only master-catalog access |
| Global AI API | Provider authentication, OAuth, secret resolution, SDK clients, HTTP transport, retries and response normalization |
| Global AI Engine | Model inference, agent execution, tool execution, routing and runtime execution |
| Global AI Database | Structured records, schemas, queries, migrations and transactions |
| Global AI Storage | Durable artifacts, tenant isolation, retention and backups |
| Application/UI | User sessions, consent, user workflows and presentation |

Core must not duplicate API transport, token exchange, secret storage, inference execution, tool execution, persistence or user-interface workflows.

## Security and lifecycle rules

- Tenant and actor identity must originate from the authenticated application layer.
- A Core policy pass is not proof of application authorization, provider authorization, OAuth consent, entitlement or API availability.
- Secret values, access tokens, refresh tokens, API keys and private keys must never be committed or exposed in Core status payloads.
- Store opaque secret references only; resolve secret material in the API/security boundary.
- Destructive, administrative, publishing, billing, training and tool-execution capabilities require explicit authorization and audit.
- A provider marked `live` in registry metadata is not considered connection-verified by Core.
- Report a live connection only after deployment-level authentication and provider smoke tests succeed.
- Core health reports zero live connections and zero provider API calls.

A successful catalog check does not establish a live provider connection.


## Official AI capability and standards register

`official_ai_capability_taxonomy.json` preserves the distinction between the repository's 40 operational domains and external classification/lifecycle references. It records 11 UK Government capability groups as a discovery framework, OECD AI-system classification dimensions, NIST AI RMF lifecycle functions, ISO AI terminology/lifecycle references and 12 internal master registers. No single external list is represented as a universal exhaustive AI taxonomy.


## Domain module architecture (2026-12-02)

All 43 domain packages now have a `modules/` directory with paired `manager.py` and `manager.php` files. Each exposes seven CORE module contracts: taxonomy, capabilities, knowledge, workflows, governance, schemas and services. The module managers are read-only catalog/contract interfaces; execution remains with the owning runtime layer. See `domain_registry.json` for the per-domain module inventory.

Adult-specific additions are: Relationships, Intimacy and Adult Wellness AI; Adult Entertainment and Publishing AI; Sexual Content Safety and Moderation AI. These remain subject to age assurance, consent, rights, jurisdictional compliance and strict child-safety safeguards.


Each of the 43 domain packages contains a `modules/` layer with seven physical submodule directories. Every submodule has paired Python/PHP managers and a `module.json` contract catalog. This is a structural and metadata foundation, not an assertion that every domain capability is production-executable.
