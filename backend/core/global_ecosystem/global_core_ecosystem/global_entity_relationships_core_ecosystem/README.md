# GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM

Read-only CORE control plane for canonical entity references, relationship taxonomy, provenance metadata and policy validation.

## Package layout

- `catalog.py`: root and 38 project-curated domain categories.
- `registry.py`: deterministic in-memory category registry.
- `models.py`: typed metadata contract.
- `policy.py`: relationship and evidence validation.
- `manager.py`: status, category inventory and policy entry point.
- `service.py`: application-facing read-only facade.
- `orchestrator.py`: discovery and health coordination.
- `data/`: standards source registry, predicate registry and master-catalog reference helpers.
- `test/`: CORE tests (singular directory name).
- Each category package has `manager.py` and `manager.php`, plus category-specific `model/`, `schema/`, `service/`, `event/`, `lifecycle/`, `authentication/`, `capabilities/`, `security/`, `docs/` and `test/` packages.

The 38 categories are project-curated coverage domains. They are not an official universal taxonomy. A separate gap-analysis is required before calling the taxonomy complete.

## Standards and predicate authority

- `data/official_semantic_standards_registry.json` records relevant W3C, IETF, Google API guidance, GLEIF/ISO and Indian government sources, with their authority types distinguished.
- `data/relationship_type_registry.json` contains 21 project-canonical predicates. They are not a universal official predicate list.
- RDF supplies a graph data model; OWL supplies ontology semantics; SKOS supports controlled taxonomies; SHACL supports graph validation; PROV-O supports provenance. GLEIF Level 2 provides a defined direct/ultimate-parent reporting model for legal entities, not every possible relationship.

## Master catalog alignment

Reference: `backend/GLOBAL_SUPREME_ECOSYSTEM_CATALOG.json`. The CORE references this master catalog and does not copy or mutate its entries.

## Scope

CORE manages taxonomy and validation only. It does not store relationship records, call provider APIs, authenticate users, run background jobs or independently confirm real-world ownership, affiliation, consent, licensing, employment or relationship claims. Validation is not proof of a real-world relationship.

## Safety

Minimize personal data; use lawful purpose, applicable consent, access controls and human review. Do not infer sensitive personal claims from catalog membership. Adult-related domains must remain lawful, consent-based and restricted to adults.
