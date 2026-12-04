# Google CORE Ecosystem

## Responsibility
CORE is the canonical identity and governance layer for Google products and services. It owns stable product identity, canonical names and aliases, product family/category, lifecycle state, public capability metadata, configuration contracts, dependency relationships, compatibility and provenance.

CORE is a **repository-defined technical layer**. It does not claim to reproduce Google's private internal core architecture.

## Owns
- Product identity and stable repository IDs
- Canonical display names, aliases and product-family relationships
- Public product metadata, category, lifecycle and availability notes
- Capability declarations and evidence-backed applicability for other layers
- Configuration schemas, shared contracts, dependency and compatibility metadata
- Source provenance, freshness and review state

## Does not own
API transport or OAuth execution (API), workload execution (ENGINE), database operations (DATABASE), file/object lifecycle (STORAGE), hosting/deployment topology (SERVER), or cloud resource provisioning (CLOUD).

## Folder and file contract
Each product namespace uses `google_<product_slug>_core_ecosystem/` where a product-level implementation is justified. Keep the canonical product identity here; other layers reference its stable ID rather than copying its metadata.

Root files: `catalog.py`, `domain_catalog.py`, `contracts.py`, `policy.py`, `registry/`, `official_catalog/`, `google_official_data/`, `manager.py`, `manager.php`, and tests.

The provider-level CORE package is `backend/global_ecosystem/google_ecosystem/google_core_ecosystem/`. Its `manager.py` and `manager.php` perform read-only evidence and package checks.

## Official data
The shared four-source register is `backend/global_ecosystem/google_ecosystem/google_official_data/`. CORE is the identity source of truth for normalized product records; it must preserve each source's own scope and never add overlapping counts into a Google-wide total.

## Evidence and status
Use `applicable`, `not_applicable`, or `unknown` for layer applicability. Record official source URL, retrieval date, source entity type, evidence status and review note. A repository folder name alone is not evidence that Google offers a product.

No live Google connection or private internal implementation is claimed.
