# COHERE CORE ECOSYSTEM

Provider: Cohere  
Parent: GLOBAL CORE ECOSYSTEM  
Root: `backend/core/global_ecosystem/global_core_ecosystem/cohere_core_ecosystem/`  
API catalog: `backend/api/global_ecosystem/global_api_ecosystem/cohere_api_ecosystem/`  
Engine: `backend/engine/global_ecosystem/global_engine_ecosystem/cohere_engine_ecosystem/`

## Mission

Cohere Core is the provider-owned, metadata-first control plane for capability identity, canonical registration, domain classification, request/result contracts, tenant boundaries, policy, lifecycle, readiness and discovery. It follows the Google Core provider-root architecture while preserving the existing capability packages and four domain groups.

## Official Cohere products

The official top-level product inventory contains seven entries:

| Product | Product package | Description |
|---|---|---|
| North | `cohere_north_core_ecosystem` | Enterprise AI workspace |
| Compass | `cohere_compass_core_ecosystem` | Enterprise search bundle: Embed + Rerank + Parse |
| Command | `cohere_command_core_ecosystem` | Generative model family |
| Embed | `cohere_embed_core_ecosystem` | Embedding models |
| Rerank | `cohere_rerank_core_ecosystem` | Relevance ranking |
| Parse | `cohere_parse_core_ecosystem` | Document parsing and vision |
| Cohere Transcribe | `cohere_transcribe_core_ecosystem` | Speech-to-text |

Aya is also represented in `cohere_aya_core_ecosystem` as an additional Cohere model family, not as an eighth top-level product. Each newly added product/model-family package contains `manager.py`, `manager.php` and `__init__.py`.

North and Compass are product surfaces, not independent HTTP endpoint families in this inventory. Compass maps to Embed, Rerank and Parse; no invented North- or Compass-specific endpoint is registered.

## Official inventory files

- `cohere_official_catalog.json`, `cohere_official_catalog.py` and `cohere_official_catalog.php`: synchronized, dated official inventory snapshots.
- The catalogue records product-to-endpoint mappings, model-family IDs, supported access platforms, SDK languages and legacy endpoint status.
- `manager.py` exposes `list_official_products()`; `manager.php` exposes `officialCatalog()`.

## Canonical provider architecture

- `catalog.py`: canonical provider and five-capability registry.
- `contracts.py`: tenant context, opaque secret references, request/result and readiness contracts.
- `policy.py`: capability validation, operation guardrails and safe metadata summaries.
- `module_service.py`: reusable read-only capability metadata service.
- `product_catalog.py`: five capability offering inventory.
- `domain_catalog.py`: four Cohere-specific capability domains and assignment.
- `domain_runtime.py`: read-only domain manager and domain entry point.
- `orchestrator.py`: capability discovery, domain inventory, health and dependency mapping.
- `manager.py`: canonical `CohereCoreManager` and `get_manager()`.
- `service.py`: provider validation and authorization facade.
- `manager.php` and `php/`: PHP interoperability contract.
- `ecosystem_manifest.json` and `product_ecosystem_index.json`: machine-readable provider and capability maps.
- `tests/`: provider-wide Google Core alignment and regression tests.

## Existing capability packages

The five existing registered capability packages remain intact:

| Capability | Package | Domain |
|---|---|---|
| Classify | `cohere_classify_core_ecosystem` | Language Understanding |
| Command | `cohere_command_core_ecosystem` | Text Generation |
| Embed | `cohere_embed_core_ecosystem` | Vector Representation |
| Rerank | `cohere_rerank_core_ecosystem` | Language Understanding |
| Tokenize | `cohere_tokenize_core_ecosystem` | Text Processing |

These capability registrations are distinct from the seven official top-level products and must not be conflated. Classify and Tokenize remain for compatibility; Classify's API endpoint is deprecated.

## Domain packages

The four domain groups are Language Understanding, Text Generation, Vector Representation and Text Processing. The root `domain_runtime.py` provides a read-only manager for each registered domain. Domain classification is metadata and does not establish model availability or API entitlement.

## Shared support areas

The existing Cohere shared support modules provide compatibility, configuration, contracts, documentation, events, exceptions, orchestration, security, testing, utilities and validation. Their existing directories are preserved.

## Layer boundaries

| Layer | Responsibility |
|---|---|
| Cohere Core | Provider/product identity, contracts, policy, lifecycle, readiness and discovery |
| Cohere API Ecosystem | HTTP transport, SDK clients, authentication adapters and response normalization |
| Cohere Engine | SDK execution, retries, timeouts, queues and scheduling |
| Database / Storage | Persistence, schemas, artifacts, retention and backups |
| Application / UI | User sessions, tenant authorization, consent and workflows |

Core performs no Cohere network calls, token exchange, SDK execution, persistence, queue execution or user workflow operations.

## Security and readiness

No provider secrets or tokens belong in Git or Core metadata. Credentials are opaque references resolved only by an approved runtime secret manager. Tenant and actor identity must originate from the authenticated application layer. Sensitive operations require explicit authorization and audit in the approved API/Engine workflow. Product/capability registration is not authorization, entitlement or proof of model availability.

All existing capabilities remain `CORE_CONTRACT_ONLY`; live provider calls are disabled. Product managers added in this change are inventory facades only and do not call Cohere.
